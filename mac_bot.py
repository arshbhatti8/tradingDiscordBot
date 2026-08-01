import subprocess
import time
import sys

def send_discord_query():
    # AppleScript is the native way to automate keystrokes on macOS
    applescript = """
    tell application "System Events"
        keystroke "/gexz"
        delay 0.5
        
        -- key code 48 is the Tab key
        key code 48 
        delay 0.5
        
        keystroke "SPY"
        delay 0.5
        
        key code 48
        delay 0.5
        
        keystroke "Strike-based"
        delay 0.5
        
        key code 48
        delay 0.5
        
        -- key code 36 is the Return/Enter key
        key code 36
    end tell
    """
    
    # Call osascript to execute the AppleScript
    subprocess.run(["osascript", "-e", applescript])

def main():
    # Check if the user provided an interval argument
    interval = None
    if len(sys.argv) > 1:
        try:
            interval = float(sys.argv[1])
        except ValueError:
            print("Error: The interval must be a number (e.g., 5 or 5.5).")
            return
            
    print("⚠️  Switch to your Mac Discord app and click the chat box NOW! ⚠️")
    print("You have 5 seconds before it starts...")
    time.sleep(5)
    
    if interval:
        print(f"🤖 Automating keystrokes every {interval} seconds... (Press Ctrl+C in this terminal to stop)")
        try:
            while True:
                print(f"Sending query at {time.strftime('%X')}...")
                send_discord_query()
                
                # Wait for the next interval before looping again
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n🛑 Stopped by user.")
    else:
        print("🤖 Automating keystrokes once...")
        send_discord_query()
        print("✅ Done!")

if __name__ == "__main__":
    main()
