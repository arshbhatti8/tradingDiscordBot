import subprocess
import time
import sys

def send_discord_query():
    # Since you are using WSL, we can ask Windows PowerShell to press the keys for us!
    ps_script = """
    Add-Type -AssemblyName System.Windows.Forms
    
    [System.Windows.Forms.SendKeys]::SendWait('/gexz')
    Start-Sleep -Milliseconds 500
    
    [System.Windows.Forms.SendKeys]::SendWait('{TAB}')
    Start-Sleep -Milliseconds 500
    
    [System.Windows.Forms.SendKeys]::SendWait('SPY')
    Start-Sleep -Milliseconds 500
    
    [System.Windows.Forms.SendKeys]::SendWait('{TAB}')
    Start-Sleep -Milliseconds 500
    
    [System.Windows.Forms.SendKeys]::SendWait('Strike-based')
    Start-Sleep -Milliseconds 500
    
    [System.Windows.Forms.SendKeys]::SendWait('{TAB}')
    Start-Sleep -Milliseconds 500
    
    [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')
    """
    
    # Call powershell.exe from inside WSL
    subprocess.run(["powershell.exe", "-Command", ps_script])

def main():
    # Check if the user provided an interval argument
    interval = None
    if len(sys.argv) > 1:
        try:
            interval = float(sys.argv[1])
        except ValueError:
            print("Error: The interval must be a number (e.g., 5 or 5.5).")
            return
            
    print("⚠️  Switch to your Windows Discord app and click the chat box NOW! ⚠️")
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
