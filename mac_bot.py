import subprocess
import time
import sys
from datetime import datetime, timedelta
import zoneinfo

def send_discord_query():
    # AppleScript is the native way to automate keystrokes on macOS
    applescript = """
    tell application "Discord" to activate
    delay 0.5
    
    tell application "System Events"
        -- Open Quick Switcher (Cmd+K)
        keystroke "k" using command down
        delay 0.5
        
        -- Search for the channel
        keystroke "gex-oi-matrix"
        delay 0.8
        
        -- Press Enter to jump to the channel
        key code 36
        delay 1.0
        
        -- Start typing the command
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
    run_now = False
    interval = None
    
    # Parse arguments
    args = sys.argv[1:]
    if "now" in args or "--now" in args:
        run_now = True
        args = [arg for arg in args if arg not in ["now", "--now"]]
        
    if len(args) > 0:
        try:
            interval = float(args[0])
        except ValueError:
            print("Error: The interval must be a number (e.g., 5 or 5.5).")
            return
            
    print("⚠️  Switch to your Mac Discord app and leave it focused! ⚠️")
    
    try:
        # We use Pacific Time since you specified PST
        tz = zoneinfo.ZoneInfo("America/Los_Angeles")
    except Exception as e:
        print(f"Error loading timezone: {e}")
        return

    try:
        while True:
            if run_now:
                wait_seconds = 0
                print("\n🚀 'now' argument detected. Starting immediately!")
            else:
                now_dt = datetime.now(tz)
                target = now_dt.replace(hour=6, minute=30, second=0, microsecond=0)
                
                # If it's already past 6:30 AM today, or it's a weekend (5=Sat, 6=Sun)
                if now_dt >= target or now_dt.weekday() >= 5:
                    # Find the next weekday
                    days_ahead = 1
                    while (now_dt + timedelta(days=days_ahead)).weekday() >= 5:
                        days_ahead += 1
                    target = (now_dt + timedelta(days=days_ahead)).replace(hour=6, minute=30, second=0, microsecond=0)
                    
                wait_seconds = (target - now_dt).total_seconds()
                print(f"\n💤 Waiting until next post time: {target.strftime('%A, %Y-%m-%d %I:%M %p %Z')}...")
            
            # Sleep in chunks to allow Ctrl+C to cancel easily
            while wait_seconds > 0:
                sleep_time = min(wait_seconds, 60)
                time.sleep(sleep_time)
                wait_seconds -= sleep_time
                
            if not run_now:
                print(f"\n🚀 Time to post! ({datetime.now(tz).strftime('%X')})")
            
            if interval:
                print(f"🤖 Automating keystrokes every {interval} seconds... (Will pause automatically at 1:00 PM PST)")
                # Loop until 1:00 PM (Market close)
                while True:
                    current_time = datetime.now(tz)
                    # If we started via 'now' we don't automatically break at 1 PM today
                    if current_time.hour >= 13 and not run_now: 
                        print("📈 Reached 1:00 PM PST. Pausing until tomorrow...")
                        break # Break to outer loop to wait for next day's 6:30 AM
                        
                    print(f"Sending query at {current_time.strftime('%X')}...")
                    send_discord_query()
                    time.sleep(interval)
            else:
                print("🤖 Automating keystrokes once...")
                send_discord_query()
                if run_now:
                    print("✅ Done! 'now' was used, exiting.")
                    return
                print("✅ Done! Will wait for the next scheduled time.")
                time.sleep(60) # Sleep slightly to avoid re-triggering in the same minute

            run_now = False # Reset flag so it schedules normally for the next day

    except KeyboardInterrupt:
        print("\n🛑 Stopped by user.")

if __name__ == "__main__":
    main()
