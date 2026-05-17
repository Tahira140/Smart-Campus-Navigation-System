"""
Smart Campus Navigation System
Main Entry Point - Choose Console or GUI mode
"""

import sys
from src.graph_builder import CampusGraph, create_sample_campus
from src.pathfinding import compare_algorithms


def console_mode():
    """Run in console mode"""
    print("\n" + "="*60)
    print("🎓 SMART CAMPUS NAVIGATION SYSTEM")
    print("="*60 + "\n")
    
    # Load or create campus
    try:
        campus = CampusGraph()
        campus.load_from_json("data/campus_map.json")
        print("✅ Campus map loaded successfully!\n")
    except FileNotFoundError:
        print("⚠️  Campus map not found. Creating sample campus...\n")
        campus = create_sample_campus()
        campus.save_to_json("data/campus_map.json")
        print("✅ Sample campus created!\n")
    
    # Display available buildings
    buildings = campus.get_all_buildings()
    print(f"📍 Available Locations ({len(buildings)}):")
    for i, building in enumerate(buildings, 1):
        print(f"   {i}. {building}")
    print()
    
    # Get user input
    try:
        print("Enter your journey details:")
        start = input("🚀 Start Location: ").strip()
        destination = input("🎯 Destination: ").strip()
        
        if start not in buildings:
            print(f"\n❌ Error: '{start}' not found in campus!")
            return
        
        if destination not in buildings:
            print(f"\n❌ Error: '{destination}' not found in campus!")
            return
        
        # Find path using both algorithms
        results = compare_algorithms(campus, start, destination)
        
    except KeyboardInterrupt:
        print("\n\n👋 Exiting... Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")


def gui_mode():
    """Run in GUI mode"""
    try:
        from gui.main_gui import main as gui_main
        
        # Ensure campus data exists
        try:
            campus = CampusGraph()
            campus.load_from_json("data/campus_map.json")
        except FileNotFoundError:
            print("Creating campus data...")
            campus = create_sample_campus()
            campus.save_to_json("data/campus_map.json")
        
        gui_main()
        
    except ImportError as e:
        print(f"\n❌ GUI Error: {e}")
        print("Missing dependencies. Install with: pip install matplotlib networkx")
        sys.exit(1)


def main():
    """Main entry point"""
    print("\n🎓 Smart Campus Navigation System")
    print("="*50)
    print("\nChoose mode:")
    print("1. Console Mode (Text-based)")
    print("2. GUI Mode (Graphical Interface)")
    print("3. Exit")
    
    try:
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == "1":
            console_mode()
        elif choice == "2":
            gui_mode()
        elif choice == "3":
            print("\n👋 Goodbye!")
            sys.exit(0)
        else:
            print("\n❌ Invalid choice!")
            
    except KeyboardInterrupt:
        print("\n\n👋 Exiting... Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
