// Global variables
let buildings = [];
let paths = [];
let currentPath = [];
let canvas, ctx;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    canvas = document.getElementById('campus-canvas');
    ctx = canvas.getContext('2d');
    
    // Load buildings and paths
    loadCampusData();
    
    // Event listeners
    document.getElementById('find-path-btn').addEventListener('click', findPath);
    document.getElementById('animate-path-btn').addEventListener('click', animatePathfinding);
    document.getElementById('compare-btn').addEventListener('click', compareAlgorithms);
    
    // Animate elements on scroll
    animateOnScroll();
});

// Animate elements
function animateOnScroll() {
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        setTimeout(() => {
            card.style.animation = 'fadeInUp 0.6s ease-out forwards';
        }, index * 100);
    });
}

// Show loading overlay
function showLoading() {
    document.getElementById('loading-overlay').classList.add('active');
}

// Hide loading overlay
function hideLoading() {
    document.getElementById('loading-overlay').classList.remove('active');
}

// Load campus data from backend
async function loadCampusData() {
    showLoading();
    try {
        // Load buildings
        const buildingsResponse = await fetch('/api/buildings');
        buildings = await buildingsResponse.json();
        
        // Load paths
        const pathsResponse = await fetch('/api/paths');
        paths = await pathsResponse.json();
        
        // Update stats
        document.getElementById('building-count').textContent = buildings.length;
        document.getElementById('path-count').textContent = paths.length;
        
        // Draw initial campus map
        drawCampusMap();
    } catch (error) {
        console.error('Error loading campus data:', error);
        showNotification('Error loading campus data!', 'error');
    } finally {
        hideLoading();
    }
}

// Show notification
function showNotification(message, type = 'info') {
    // You can implement a toast notification system here
    alert(message);
}

// Draw campus map on canvas with enhanced graphics
function drawCampusMap(highlightPath = []) {
    // Clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    // Find min/max coordinates for scaling
    let minX = Infinity, maxX = -Infinity;
    let minY = Infinity, maxY = -Infinity;
    
    buildings.forEach(b => {
        minX = Math.min(minX, b.x);
        maxX = Math.max(maxX, b.x);
        minY = Math.min(minY, b.y);
        maxY = Math.max(maxY, b.y);
    });
    
    const padding = 150;  // Padding keeps space around the map
    const scaleX = (canvas.width - 2 * padding) / (maxX - minX || 1);
    const scaleY = (canvas.height - 2 * padding) / (maxY - minY || 1);
    const scale = Math.min(scaleX, scaleY) * 0.6;  // Slightly zoomed out for centered view
    
    // Helper function to transform coordinates
    function transform(x, y) {
        return {
            x: padding + (x - minX) * scale,
            y: padding + (y - minY) * scale
        };
    }
    
    // Draw grid background
    ctx.strokeStyle = 'rgba(102, 126, 234, 0.1)';
    ctx.lineWidth = 1;
    for (let i = 0; i < canvas.width; i += 50) {
        ctx.beginPath();
        ctx.moveTo(i, 0);
        ctx.lineTo(i, canvas.height);
        ctx.stroke();
    }
    for (let i = 0; i < canvas.height; i += 50) {
        ctx.beginPath();
        ctx.moveTo(0, i);
        ctx.lineTo(canvas.width, i);
        ctx.stroke();
    }
    
    // Draw paths (edges) with glow effect
    ctx.strokeStyle = '#d0d0d0';
    ctx.lineWidth = 3;
    ctx.shadowBlur = 5;
    ctx.shadowColor = 'rgba(0, 0, 0, 0.2)';
    
    paths.forEach(path => {
        const from = buildings.find(b => b.name === path.from);
        const to = buildings.find(b => b.name === path.to);
        
        if (from && to) {
            const p1 = transform(from.x, from.y);
            const p2 = transform(to.x, to.y);
            
            ctx.beginPath();
            ctx.moveTo(p1.x, p1.y);
            ctx.lineTo(p2.x, p2.y);
            ctx.stroke();
        }
    });
    
    ctx.shadowBlur = 0;
    
    // Highlight selected path with animation effect
    if (highlightPath.length > 1) {
        ctx.strokeStyle = '#ff4444';
        ctx.lineWidth = 6;
        ctx.shadowBlur = 15;
        ctx.shadowColor = 'rgba(255, 68, 68, 0.6)';
        
        for (let i = 0; i < highlightPath.length - 1; i++) {
            const from = buildings.find(b => b.name === highlightPath[i]);
            const to = buildings.find(b => b.name === highlightPath[i + 1]);
            
            if (from && to) {
                const p1 = transform(from.x, from.y);
                const p2 = transform(to.x, to.y);
                
                // Draw gradient line
                const gradient = ctx.createLinearGradient(p1.x, p1.y, p2.x, p2.y);
                gradient.addColorStop(0, '#ff4444');
                gradient.addColorStop(1, '#ff6b6b');
                
                ctx.strokeStyle = gradient;
                ctx.beginPath();
                ctx.moveTo(p1.x, p1.y);
                ctx.lineTo(p2.x, p2.y);
                ctx.stroke();
            }
        }
        ctx.shadowBlur = 0;
    }
    
    // Draw buildings (nodes) with enhanced styling
    buildings.forEach(building => {
        const pos = transform(building.x, building.y);
        
        // Determine color
        let color = '#667eea';
        let glowColor = 'rgba(102, 126, 234, 0.5)';
        
        if (highlightPath.length > 0) {
            if (building.name === highlightPath[0]) {
                color = '#4CAF50';
                glowColor = 'rgba(76, 175, 80, 0.6)';
            } else if (building.name === highlightPath[highlightPath.length - 1]) {
                color = '#ff9800';
                glowColor = 'rgba(255, 152, 0, 0.6)';
            } else if (highlightPath.includes(building.name)) {
                color = '#ff4444';
                glowColor = 'rgba(255, 68, 68, 0.6)';
            }
        }
        
        // Draw glow effect
        ctx.shadowBlur = 20;
        ctx.shadowColor = glowColor;
        
        // Draw outer circle (glow)
        ctx.fillStyle = color;
        ctx.beginPath();
        ctx.arc(pos.x, pos.y, 18, 0, 2 * Math.PI);
        ctx.fill();
        
        // Draw inner circle
        ctx.shadowBlur = 0;
        ctx.fillStyle = 'white';
        ctx.beginPath();
        ctx.arc(pos.x, pos.y, 14, 0, 2 * Math.PI);
        ctx.fill();
        
        // Draw center dot
        ctx.fillStyle = color;
        ctx.beginPath();
        ctx.arc(pos.x, pos.y, 8, 0, 2 * Math.PI);
        ctx.fill();
        
        // Draw label with enhanced styling
        ctx.font = 'bold 13px Arial';
        const textWidth = ctx.measureText(building.name).width;
        
        // Label background with gradient
        const gradient = ctx.createLinearGradient(
            pos.x - textWidth/2 - 8, pos.y - 32,
            pos.x + textWidth/2 + 8, pos.y - 14
        );
        gradient.addColorStop(0, 'rgba(255, 255, 255, 0.95)');
        gradient.addColorStop(1, 'rgba(245, 247, 255, 0.95)');
        
        ctx.fillStyle = gradient;
        ctx.shadowBlur = 10;
        ctx.shadowColor = 'rgba(0, 0, 0, 0.2)';
        roundRect(ctx, pos.x - textWidth/2 - 8, pos.y - 32, textWidth + 16, 22, 8);
        ctx.fill();
        
        // Label border
        ctx.strokeStyle = color;
        ctx.lineWidth = 2;
        ctx.shadowBlur = 0;
        roundRect(ctx, pos.x - textWidth/2 - 8, pos.y - 32, textWidth + 16, 22, 8);
        ctx.stroke();
        
        // Label text
        ctx.fillStyle = '#1a1a2e';
        ctx.shadowBlur = 0;
        ctx.fillText(building.name, pos.x - textWidth/2, pos.y - 16);
    });
}

// Helper function to draw rounded rectangle
function roundRect(ctx, x, y, width, height, radius) {
    ctx.beginPath();
    ctx.moveTo(x + radius, y);
    ctx.lineTo(x + width - radius, y);
    ctx.quadraticCurveTo(x + width, y, x + width, y + radius);
    ctx.lineTo(x + width, y + height - radius);
    ctx.quadraticCurveTo(x + width, y + height, x + width - radius, y + height);
    ctx.lineTo(x + radius, y + height);
    ctx.quadraticCurveTo(x, y + height, x, y + height - radius);
    ctx.lineTo(x, y + radius);
    ctx.quadraticCurveTo(x, y, x + radius, y);
    ctx.closePath();
}

// Find path using selected algorithm
async function findPath() {
    const start = document.getElementById('start-location').value;
    const destination = document.getElementById('destination').value;
    const algorithm = document.querySelector('input[name="algorithm"]:checked').value;
    
    // Validate
    if (!start || !destination) {
        showNotification('⚠️ Please select both start and destination!', 'warning');
        return;
    }
    
    if (start === destination) {
        showNotification('⚠️ Start and destination cannot be the same!', 'warning');
        return;
    }
    
    // Show loading
    showLoading();
    const btn = document.getElementById('find-path-btn');
    const originalHTML = btn.innerHTML;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i><span>Calculating...</span>';
    btn.disabled = true;
    
    try {
        const response = await fetch('/api/find-path', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ start, destination, algorithm })
        });
        
        const result = await response.json();
        
        if (result.success) {
            currentPath = result.path;
            displayResults(result);
            drawCampusMap(result.path);
            updateStatsDashboard(result);
        } else {
            showNotification('❌ No path found!', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('❌ Error finding path!', 'error');
    } finally {
        hideLoading();
        btn.innerHTML = originalHTML;
        btn.disabled = false;
    }
}

// Update stats dashboard
function updateStatsDashboard(result) {
    const dashboard = document.getElementById('stats-dashboard');
    dashboard.style.display = 'grid';
    
    document.getElementById('stat-distance').textContent = result.distance + ' m';
    document.getElementById('stat-nodes').textContent = result.nodes_explored;
    document.getElementById('stat-time').textContent = result.execution_time + ' ms';
    
    const efficiency = result.algorithm === 'A*' ? '⚡ High' : '🐌 Low';
    document.getElementById('stat-efficiency').textContent = efficiency;
}

// Display results
function displayResults(result) {
    const resultsSection = document.getElementById('results-section');
    const resultsContent = document.getElementById('results-content');
    
    const pathStr = result.path.join(' <i class="fas fa-arrow-right"></i> ');
    const algoIcon = result.algorithm === 'A*' ? 'fa-brain' : 'fa-search';
    
    resultsContent.innerHTML = `
        <div class="path-display">
            <div class="result-label">
                <i class="fas fa-route"></i> Optimal Path:
            </div>
            <div style="margin-top: 10px; line-height: 2;">${pathStr}</div>
        </div>
        
        <div class="result-item" style="padding: 12px; margin: 8px 0; background: white; border-radius: 8px;">
            <span class="result-label"><i class="fas ${algoIcon}"></i> Algorithm:</span> 
            <strong>${result.algorithm}</strong>
        </div>
        
        <div class="result-item" style="padding: 12px; margin: 8px 0; background: white; border-radius: 8px;">
            <span class="result-label"><i class="fas fa-road"></i> Distance:</span> 
            <strong>${result.distance} meters</strong>
        </div>
        
        <div class="result-item" style="padding: 12px; margin: 8px 0; background: white; border-radius: 8px;">
            <span class="result-label"><i class="fas fa-project-diagram"></i> Nodes Explored:</span> 
            <strong>${result.nodes_explored}</strong>
        </div>
        
        <div class="result-item" style="padding: 12px; margin: 8px 0; background: white; border-radius: 8px;">
            <span class="result-label"><i class="fas fa-stopwatch"></i> Execution Time:</span> 
            <strong>${result.execution_time} ms</strong>
        </div>
        
        ${result.estimated_time !== "N/A" ? `
        <div class="result-item" style="padding: 12px; margin: 8px 0; background: white; border-radius: 8px;">
            <span class="result-label"><i class="fas fa-clock"></i> Estimated Time:</span> 
            <strong>${result.estimated_time}</strong>
        </div>
        ` : ''}
    `;
    
    resultsSection.style.display = 'block';
}

// Animate pathfinding step by step
async function animatePathfinding() {
    const start = document.getElementById('start-location').value;
    const destination = document.getElementById('destination').value;
    const algorithm = document.querySelector('input[name="algorithm"]:checked').value;
    
    // Validate
    if (!start || !destination) {
        showNotification('⚠️ Please select both start and destination!', 'warning');
        return;
    }
    
    if (start === destination) {
        showNotification('⚠️ Start and destination cannot be the same!', 'warning');
        return;
    }
    
    // Show loading
    showLoading();
    const btn = document.getElementById('animate-path-btn');
    if (btn) {
        const originalHTML = btn.innerHTML;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i><span>Loading...</span>';
        btn.disabled = true;
        
        try {
            const response = await fetch('/api/find-path-animated', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ start, destination, algorithm })
            });
            
            const result = await response.json();
            
            if (result.success) {
                // Show the animation
                hideLoading();
                await playAnimation(result);
                currentPath = result.path;
                updateStatsDashboard(result);
            } else {
                showNotification('❌ No path found!', 'error');
            }
        } catch (error) {
            console.error('Error:', error);
            showNotification('❌ Error animating path!', 'error');
        } finally {
            hideLoading();
            btn.innerHTML = originalHTML;
            btn.disabled = false;
        }
    }
}

// Play step-by-step animation of pathfinding
async function playAnimation(result) {
    const steps = result.steps || [];
    const finalPath = result.path || [];
    let exploredNodes = new Set();
    
    // Show animation info card
    const infoCard = document.getElementById('animation-info-card');
    if (infoCard) infoCard.style.display = 'block';
    
    // Clear any previous animation
    drawCampusMap([]);
    
    // Draw steps with delays
    for (let i = 0; i < steps.length; i++) {
        const stepData = Array.isArray(steps[i]) ? steps[i] : [steps[i].node, steps[i].g_cost, steps[i].f_cost];
        const nodeName = stepData[0];
        const gCost = stepData[1];
        const fCost = stepData[2];
        
        exploredNodes.add(nodeName);
        
        // Wait 300ms between steps
        await new Promise(resolve => setTimeout(resolve, 300));
        
        // Draw canvas with explored nodes highlighted
        drawCampusMapWithExploration(finalPath, exploredNodes, nodeName);
        
        // Update animation info
        const infoEl = document.getElementById('animation-info');
        if (infoEl) {
            infoEl.innerHTML = `
                <div style="color: #667eea; font-weight: bold;">
                    🔍 Exploring: <strong>${nodeName}</strong> (${i + 1}/${steps.length})
                </div>
                <div style="font-size: 12px; color: #999; margin-top: 5px;">
                    Cost: g=${gCost.toFixed(2)} | f=${fCost.toFixed(2)}
                </div>
            `;
        }
    }
    
    // Wait a bit, then draw final path
    await new Promise(resolve => setTimeout(resolve, 500));
    drawCampusMap(finalPath);
    
    // Final results
    displayResults(result);
    const infoEl = document.getElementById('animation-info');
    if (infoEl) {
        infoEl.innerHTML = `
            <div style="color: #2ecc71; font-weight: bold; font-size: 16px;">
                ✅ Path found! (${steps.length} nodes explored)
            </div>
        `;
    }
}

// Draw campus map with exploration visualization
function drawCampusMapWithExploration(highlightPath = [], exploredNodes = new Set(), currentNode = null) {
    // Clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    // Find min/max coordinates for scaling
    let minX = Infinity, maxX = -Infinity;
    let minY = Infinity, maxY = -Infinity;
    
    buildings.forEach(b => {
        minX = Math.min(minX, b.x);
        maxX = Math.max(maxX, b.x);
        minY = Math.min(minY, b.y);
        maxY = Math.max(maxY, b.y);
    });
    
    const padding = 150;
    const scaleX = (canvas.width - 2 * padding) / (maxX - minX || 1);
    const scaleY = (canvas.height - 2 * padding) / (maxY - minY || 1);
    const scale = Math.min(scaleX, scaleY) * 0.7;
    
    // Helper function to transform coordinates
    function transform(x, y) {
        return {
            x: padding + (x - minX) * scale,
            y: padding + (y - minY) * scale
        };
    }
    
    // Draw grid background
    ctx.fillStyle = 'rgba(100, 100, 120, 0.05)';
    for (let i = 0; i < canvas.width; i += 50) {
        for (let j = 0; j < canvas.height; j += 50) {
            ctx.fillRect(i, j, 25, 25);
        }
    }
    
    // Draw edges
    ctx.strokeStyle = 'rgba(100, 150, 200, 0.3)';
    ctx.lineWidth = 2;
    ctx.shadowBlur = 5;
    ctx.shadowColor = 'rgba(100, 150, 200, 0.2)';
    
    paths.forEach(path => {
        const fromBuilding = buildings.find(b => b.name === path.from);
        const toBuilding = buildings.find(b => b.name === path.to);
        
        if (fromBuilding && toBuilding) {
            const from = transform(fromBuilding.x, fromBuilding.y);
            const to = transform(toBuilding.x, toBuilding.y);
            
            ctx.beginPath();
            ctx.moveTo(from.x, from.y);
            ctx.lineTo(to.x, to.y);
            ctx.stroke();
        }
    });
    
    // Draw path edges in red
    for (let i = 0; i < highlightPath.length - 1; i++) {
        const fromBuilding = buildings.find(b => b.name === highlightPath[i]);
        const toBuilding = buildings.find(b => b.name === highlightPath[i + 1]);
        
        if (fromBuilding && toBuilding) {
            const from = transform(fromBuilding.x, fromBuilding.y);
            const to = transform(toBuilding.x, toBuilding.y);
            
            ctx.strokeStyle = '#ff4757';
            ctx.lineWidth = 4;
            ctx.shadowBlur = 10;
            ctx.shadowColor = 'rgba(255, 71, 87, 0.6)';
            ctx.beginPath();
            ctx.moveTo(from.x, from.y);
            ctx.lineTo(to.x, to.y);
            ctx.stroke();
        }
    }
    
    ctx.shadowBlur = 0;
    
    // Draw buildings
    buildings.forEach(building => {
        const pos = transform(building.x, building.y);
        
        // Determine color based on state
        let color = '#4a7fa7';
        if (highlightPath.includes(building.name)) {
            color = '#ff4757';  // Red for path nodes
        } else if (currentNode === building.name) {
            color = '#ffa502';  // Orange for currently exploring
        } else if (exploredNodes.has(building.name)) {
            color = '#ffd93d';  // Yellow for explored
        }
        
        // Draw outer circle (border)
        ctx.shadowBlur = 8;
        ctx.shadowColor = 'rgba(0, 0, 0, 0.3)';
        ctx.fillStyle = color;
        ctx.beginPath();
        ctx.arc(pos.x, pos.y, 18, 0, 2 * Math.PI);
        ctx.fill();
        
        // Draw inner circle
        ctx.shadowBlur = 0;
        ctx.fillStyle = 'white';
        ctx.beginPath();
        ctx.arc(pos.x, pos.y, 14, 0, 2 * Math.PI);
        ctx.fill();
        
        // Draw center dot
        ctx.fillStyle = color;
        ctx.beginPath();
        ctx.arc(pos.x, pos.y, 8, 0, 2 * Math.PI);
        ctx.fill();
        
        // Draw label
        ctx.font = 'bold 13px Arial';
        const textWidth = ctx.measureText(building.name).width;
        
        // Label background
        const gradient = ctx.createLinearGradient(
            pos.x - textWidth/2 - 8, pos.y - 32,
            pos.x + textWidth/2 + 8, pos.y - 14
        );
        gradient.addColorStop(0, 'rgba(255, 255, 255, 0.95)');
        gradient.addColorStop(1, 'rgba(245, 247, 255, 0.95)');
        
        ctx.fillStyle = gradient;
        ctx.shadowBlur = 10;
        ctx.shadowColor = 'rgba(0, 0, 0, 0.2)';
        roundRect(ctx, pos.x - textWidth/2 - 8, pos.y - 32, textWidth + 16, 22, 8);
        ctx.fill();
        
        // Label border
        ctx.strokeStyle = color;
        ctx.lineWidth = 2;
        ctx.shadowBlur = 0;
        roundRect(ctx, pos.x - textWidth/2 - 8, pos.y - 32, textWidth + 16, 22, 8);
        ctx.stroke();
        
        // Label text
        ctx.fillStyle = '#1a1a2e';
        ctx.shadowBlur = 0;
        ctx.fillText(building.name, pos.x - textWidth/2, pos.y - 16);
    });
}

// Compare both algorithms
async function compareAlgorithms() {
    const start = document.getElementById('start-location').value;
    const destination = document.getElementById('destination').value;
    
    // Validate
    if (!start || !destination) {
        showNotification('⚠️ Please select both start and destination!', 'warning');
        return;
    }
    
    if (start === destination) {
        showNotification('⚠️ Start and destination cannot be the same!', 'warning');
        return;
    }
    
    // Show loading
    showLoading();
    const btn = document.getElementById('compare-btn');
    const originalHTML = btn.innerHTML;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i><span>Comparing...</span>';
    btn.disabled = true;
    
    try {
        const response = await fetch('/api/compare', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ start, destination })
        });
        
        const result = await response.json();
        
        displayComparison(result);
        drawCampusMap(result.astar.path);
        
        // Update stats with A* data
        updateStatsDashboard({
            distance: result.astar.distance,
            nodes_explored: result.astar.nodes_explored,
            execution_time: result.astar.execution_time,
            algorithm: 'A*'
        });
    } catch (error) {
        console.error('Error:', error);
        showNotification('❌ Error comparing algorithms!', 'error');
    } finally {
        hideLoading();
        btn.innerHTML = originalHTML;
        btn.disabled = false;
    }
}

// Display comparison results
function displayComparison(result) {
    const resultsSection = document.getElementById('results-section');
    const resultsContent = document.getElementById('results-content');
    
    const pathStr = result.astar.path.join(' <i class="fas fa-arrow-right"></i> ');
    
    resultsContent.innerHTML = `
        <div class="path-display">
            <div class="result-label">
                <i class="fas fa-route"></i> Optimal Path:
            </div>
            <div style="margin-top: 10px; line-height: 2;">${pathStr}</div>
        </div>
        
        <h3 style="margin: 20px 0 15px; color: var(--dark);">
            <i class="fas fa-chart-bar"></i> Algorithm Comparison
        </h3>
        
        <table class="comparison-table">
            <thead>
                <tr>
                    <th><i class="fas fa-list"></i> Metric</th>
                    <th><i class="fas fa-brain"></i> A* Algorithm</th>
                    <th><i class="fas fa-search"></i> UCS Algorithm</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Distance (m)</strong></td>
                    <td>${result.astar.distance}</td>
                    <td>${result.ucs.distance}</td>
                </tr>
                <tr>
                    <td><strong>Nodes Explored</strong></td>
                    <td style="color: #4CAF50; font-weight: bold;">${result.astar.nodes_explored} ✓</td>
                    <td style="color: #ff4444;">${result.ucs.nodes_explored}</td>
                </tr>
                <tr>
                    <td><strong>Time (ms)</strong></td>
                    <td>${result.astar.execution_time}</td>
                    <td>${result.ucs.execution_time}</td>
                </tr>
            </tbody>
        </table>
        
        <div class="improvement-badge">
            <i class="fas fa-trophy"></i> A* explored ${result.improvement}% fewer nodes than UCS!
        </div>
    `;
    
    resultsSection.style.display = 'block';
}
