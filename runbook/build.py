import json,re
P=[]
def ph(id,short,name,goal,done,skills,steps,gate=False):
    d=dict(id=id,short=short,name=name,goal=goal,done=done,skills=skills,steps=steps)
    if gate:d["gate"]=True
    P.append(d)
def s(id,t,d,c=None,tag=None):
    r=[id,t,d]
    if c or tag:r.append(c)
    if tag:r.append(tag)
    return r

ph("phase-0","Phase 0","Phase 0: Gear and power",
 "Everything bought, delivered and running on battery power.",
 "The Mac mini boots on UPS power and every rack part is in hand.",
 "Physical install and power planning",[
 s("p0-1","Micro Center run (done Nov 28)","Mac mini M4 16GB/256GB, YubiKey 5C NFC two-pack, 10 ft HDMI, 3 ft Cat6, and the USB-C to USB-B cable for the UPS. Check your APC BN650M1's data port before relying on that cable: it fits a square USB-B port."),
 s("p0-2","Amazon parts","Silver 8U 10-inch rack (10.45 W x 9.45 D x 16.65 H in), Mac mini 1.5U mount, GeeekPi 1U vented shelves (one for the Sabrent, one saved for the HP), 4-outlet 10-inch PDU, 19V 4.74A adapter for the EX4100, silicone grip pads, 18 to 20 inch reusable zip ties. The HP EliteDesk is ordered for Side B."),
 s("p0-3","Power the Sabrent","Repurpose a 12V adapter. Read the label on the dock's DC input first: exactly 12V, 3A or more (4A is safest), 5.5 x 2.1 mm plug, center-positive. A loose plug causes drive dropouts mid-copy.",None,"Check the label"),
 s("p0-4","Test the BN650M1 battery","Plug the Mac mini into a battery outlet and the UPS's USB into the Mac. Unplug the UPS from the wall for 2 minutes and watch the charge. If it drops fast or beeps a battery fault, the APC RBC154 replacement goes on the Christmas list.","pmset -g ps\npmset -g batt"),
 s("p0-5","Pick the spot","Under the standing desk in the office, a few inches from the wall, clear of the desk legs and motor. Not the laundry-room closet."),
 s("p0-6","Label the EX4100 drives","Mark bays 1, 2 and 3 before anything moves. The order matters if the volume ever has to be rebuilt.")])

ph("phase-1","Phase 1","Phase 1: Set up the Mac mini",
 "A server you can trust and reach from anywhere. About 2 to 3 hours.",
 "You can SSH and screen-share in from outside the house, and the Mac comes back on by itself after a power cut (with FileVault, you log in once at the Mac).",
 "Endpoint hardening, hardware MFA, zero-trust remote access, IP management",[
 s("p1-1","Update macOS and name it","Update fully first, then give it a server-style name.","softwareupdate --list\nsudo softwareupdate -ia --restart\n\nsudo scutil --set ComputerName studio-hub\nsudo scutil --set HostName studio-hub\nsudo scutil --set LocalHostName studio-hub"),
 s("p1-2","Energy settings","Never sleep, wake for network access, restart after a power failure.","sudo pmset -a sleep 0 disksleep 0 displaysleep 15 womp 1 autorestart 1 powernap 0\npmset -g"),
 s("p1-3","UPS shutdown","With the UPS's USB plugged in, shut down cleanly at 50% battery or 10 minutes left, whichever comes first.","pmset -g ps                      # should list the UPS\nsudo pmset -u haltlevel 50 haltremain 10\npmset -g"),
 s("p1-4","Reserve its IP on the eero","Done: Mac-mini reserved at 192.168.5.18. In the eero app, tap Edit on it: the hardware address must match the Ethernet one below (not Wi-Fi), and rename it studio-hub. Then renew the lease: System Settings, Network, Ethernet, Details, TCP/IP, Renew DHCP Lease. Later: EX4100 at 192.168.5.19, HP at 192.168.5.20. No port forwards or firewall rules on the eero.","ifconfig en0 | grep ether      # compare with the eero app\nipconfig getifaddr en0         # should print 192.168.5.18"),
 s("p1-5","Security keys on your accounts","The Mac mini has no NFC reader: plug the key into a USB-C port and touch it (NFC is for the iPhone). Register two keys everywhere, one on your keychain and one kept away from the office. Apple Account: System Settings, your name, Sign-In & Security, Security Keys (Apple requires two). Google: myaccount.google.com, Security, Passkeys and security keys. GitHub: Settings, Password and authentication, Passkeys. The Google or GitHub account you use to sign in to Tailscale is the one that matters most: protecting it with the keys is what protects Tailscale."),
 s("p1-5b","Touch ID and passkeys at the desk","When you get the Magic Keyboard with Touch ID (USB-C, MXCK3LL/A, about $149): connect it with its cable once to pair, then System Settings, Touch ID & Password, Add Fingerprint. After that it works wireless. Chrome: sign in to Chrome so your Google Password Manager passkeys sync, and Touch ID approves them. No keyboard yet: when a site asks for a passkey, pick use a phone, scan the QR code with your iPhone and approve with Face ID. Optional: an Apple Watch can unlock the Mac and approve admin prompts (Touch ID & Password, Use Apple Watch). Last, let sudo take your fingerprint. Touch ID only works at the desk; over Tailscale you'll still type your password.","# Touch ID for sudo (survives macOS updates)\nsed -e 's/^#auth/auth/' /etc/pam.d/sudo_local.template | sudo tee /etc/pam.d/sudo_local\n# open a NEW Terminal window and test:\nsudo -v"),
 s("p1-6","Turn on FileVault","Save the recovery key in your password manager. After a power-cut restart, someone logs in at the Mac before remote access works.","sudo fdesetup enable\nfdesetup status"),
 s("p1-7","Firewall on, sharing off","Turn on the firewall and stealth mode. In System Settings, General, Sharing, turn off everything except Screen Sharing and Remote Login.","sudo /usr/libexec/ApplicationFirewall/socketfilterfw --setglobalstate on\nsudo /usr/libexec/ApplicationFirewall/socketfilterfw --setstealthmode on\nsudo /usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate"),
 s("p1-8","Install Tailscale","Standalone app from tailscale.com/download on the Mac mini, MacBook and iPhone. Sign in with the Google or GitHub account you protected with your security keys in p1-5 (that is Tailscale's MFA). In the admin console (login.tailscale.com), turn off key expiry for studio-hub (and later the HP) so the servers never drop off.","/Applications/Tailscale.app/Contents/MacOS/Tailscale status"),
 s("p1-9","SSH with keys only","Copy your MacBook's key over, then turn off password logins. Keep your first SSH session open and test a second one before closing it.","# On the MacBook\nssh-keygen -t ed25519 -C \"chad-macbook\"\nssh-copy-id chad@studio-hub\n\n# On the Mac mini\nprintf 'PasswordAuthentication no\\nKbdInteractiveAuthentication no\\n' | sudo tee /etc/ssh/sshd_config.d/100-keys-only.conf\nsudo launchctl kickstart -k system/com.openssh.sshd","Test before closing"),
 s("p1-10","Test from outside","MacBook on your phone's hotspot, Tailscale on. SSH in and open Screen Sharing.","ssh chad@studio-hub\nopen vnc://studio-hub"),
 s("p1-11","Install the tools","Command line tools, Homebrew, then the utilities. macOS's own rsync is limited, so the plan uses Homebrew's.","xcode-select --install\n/bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"\nbrew install rclone smartmontools rsync git jq"),
 s("p1-12","Prep the T7","Copy off anything on it first. Then erase it as APFS named Hot and leave it plugged in.","diskutil list external\ndiskutil eraseDisk APFS Hot GPT diskN     # N from the list above","Erases the drive"),
 s("p1-13","Record a baseline","Save the hardware and power settings so you can compare later.","mkdir -p ~/homelab\nsystem_profiler SPHardwareDataType > ~/homelab/baseline.txt\npmset -g >> ~/homelab/baseline.txt")])

ph("rack-day","Rack","Rack day: tonight",
 "Build the silver 8U rack under the standing desk and put everything in it. You have every part except the HP. About 2 hours.",
 "Everything is racked, cables survive the desk's full travel, and the Mac mini, drives and Tailscale all come back up.",
 "Rack layout, power distribution, cable management, planned shutdown and startup",[
 s("r-0","Measure the clearance","Floor to the lowest point of the desk frame at its lowest setting. The rack is 16.65 in (the eero now sits inside it). Leave 2 in of air, plus room for the CalDigit hub on the top plate later."),
 s("r-1","If anything is already running, shut it down","First time racking? Skip this. Otherwise eject the drives, then shut down.","diskutil eject /Volumes/Hot\ndiskutil list external     # eject any other external volumes\nsudo shutdown -h now"),
 s("r-2","Assemble the rack","The rails are threaded M6. Use the M6 x 14mm screws from the rack box (16mm also fine; 10mm only on thin ears). Start every screw by hand so it doesn't cross-thread."),
 s("r-3","Layout, top to bottom (as built Dec 4)","Top: Mac mini in its rack mount, Ethernet through the mount's keystone. Next: the eero 6 on a shelf inside the rack. Next: an open space (about 2U) for the HP on its own shelf right under the eero (Side B). Next: the Sabrent on a vented shelf, with the T7 4TB (Hot) lying beside it. Bottom 1U: the PDU. No brush panel (removed to make room); route cables out the back. Top plate is free for the CalDigit hub later. The Wavlink 4-bay DAS and the APC UPS sit beside the rack. The eero's 2 Ethernet ports are both in use, so the HP will need a small gigabit switch."),
 s("r-hub","Thunderbolt hub on the top plate","When you get the CalDigit Element Hub: grip pad under it, front ports facing out, and its included 0.8m cable to one of the Mac mini's rear Thunderbolt ports. It's powered by the Mac mini, so it takes no PDU outlet. This is where shuttle SSDs and extra drives plug in for check-in, offloads and Dupe Patrol scans. All its ports share one 40Gb/s link, so a few drives at once run a little slower.","system_profiler SPThunderboltDataType | grep -E \"Device Name|Speed\"\ndiskutil list external",None),
 s("r-4","Secure the Sabrent","Grip pads underneath, plus one reusable zip tie through the shelf vents and over the dock. Keep the drive bays and SD slot clear."),
 s("r-5","Power","Screw the BN650M1 to the desk leg or wall beside the rack. PDU cord into a UPS battery outlet (not surge-only). Mac mini and Sabrent into the PDU. eero into a UPS battery outlet directly, since the PDU's 4 outlets fill up once the HP and a switch arrive. UPS USB to the Mac mini."),
 s("r-6","Slack for the desk's travel","Power, monitor and Ethernet in a tray or chain. Run the desk all the way up and down once and check nothing pulls."),
 s("r-7","Power on in order","UPS, then the Sabrent, then the Mac mini. Then check drives, the UPS link and Tailscale.","diskutil list external\npmset -g ps\n/Applications/Tailscale.app/Contents/MacOS/Tailscale status"),
 s("r-8","Monitor's second input","HDMI from the Mac mini to the monitor's second input. Switch between the Mac mini and the MacBook dock with the monitor's input button.")])

ph("office-net","Network","Office network",
 "A solid wired path from the office back to the main eero.",
 "The Mac mini (and later the HP) are wired, and their IP reservations hold.",
 "Network design, wired vs wireless backhaul, structured cabling, VLANs",[
 s("n-1","Office eero, two ports","With the office eero as a satellite, both its Ethernet ports serve devices: port 1 to the Mac mini, port 2 saved for the HP."),
 s("n-2","Get an Ethernet run installed","From the main eero in the network closet to the office. Then the office eero gets wired backhaul."),
 s("n-3","Add a switch if you run out of ports","An 8-port gigabit managed switch (like the TP-Link TL-SG108E) on a 1U shelf. Managed means VLANs later, a good resume skill."),
 s("n-4","Re-check IP reservations","After every move. Reserved in the eero app: Mac mini (Ethernet) 192.168.5.18. Suggested next to it: EX4100 192.168.5.19, HP 192.168.5.20. No port forwards; Tailscale handles remote access.","ipconfig getifaddr en0"),
 s("n-5","Test the speed between machines","Once the HP is in, confirm close to 940 Mbit/s over the wire.","# On the HP: iperf3 -s\nbrew install iperf3\niperf3 -c studio-svc")])

ph("hub-build","Hub","Hub build: merge the three apps",
 "Dupe Patrol, Project Archive and tether-backup become one tested hub, built with Claude Code one item at a time. Runs on the MacBook in parallel with the hardware phases.",
 "Every item in DATA_SAFETY.md is fixed with a passing test, the hub runs on the Mac mini, and the old tools are retired after a clean week.",
 "Software architecture, test-driven fixes, data migration, change management",[
 s("h-1","Freeze what works","Commit and tag each repo so you can always get back.","cd ~/Documents/repos/dupepatrol && git status && git tag pre-merge\ncd ~/Documents/repos/projectarchive && git status && git tag pre-merge\ncd ~/Developer/shootsafe && git status && git tag pre-merge"),
 s("h-2","P3: re-hash before every removal (done Nov 29)","Dupe Patrol's Bin now re-reads and hashes both copies, with a same-file guard. Merged and tagged p3-fixed."),
 s("h-3","P2: tether verifies with SHA-256","Size matches no longer count as safe. Rows are marked, never deleted, with a wrong-drive HOLD flag. After it merges, run verify by hand at your desk with the backup drive connected.","cd ~/Developer/shootsafe/tether-backup\npython3 tether_backup_check.py verify","Run verify at your desk"),
 s("h-4","P1: remove the \"New Volume\" fallback","Project Archive refuses to archive until you pick a destination drive."),
 s("h-5","P7: byte-check same-name files","A same-name, same-size file is hashed before it counts as already archived."),
 s("h-6","Extract HubCore","Start from Dupe Patrol's tested code. All existing scenario tests stay green.","swift build\nswift test"),
 s("h-7","Move both apps onto HubCore","Dupe Patrol first, then Project Archive with tests written first. Fold in P5 (Capture One sessions), P6 (one raw table), P4 (UUID drive identity) and P8 (edit matching)."),
 s("h-8","Backup module, CLI and agent","Headless first: P2 and P9 for real, plus P10 and P13. One agent, no destructive actions from the background."),
 s("h-9","Migrate the old databases","Snapshot with SQLite's backup command, import read-only, and review the reconciliation report.","mkdir -p ~/HubMigration\nsqlite3 ~/Library/Application\\ Support/DupePatrol/dupepatrol.sqlite \".backup '$HOME/HubMigration/dupepatrol.sqlite'\"\nsqlite3 ~/Library/Application\\ Support/ProjectArchive/archive.sqlite \".backup '$HOME/HubMigration/archive.sqlite'\"\nsqlite3 ~/Library/Application\\ Support/TetherBackupCheck/ledger.db \".backup '$HOME/HubMigration/ledger.db'\"","Stop and ask"),
 s("h-10","Hub app UI","One window in Project Archive's style: Backup, Patrols, Bin, Cleanup, Queue, Archive and Drives."),
 s("h-11","Install on the Mac mini","Push to a private repo on the Mac mini over Tailscale, build, and load the agent. Update CLAUDE.md so pushes go only to studio-hub, and only when you say.","# From the MacBook\nssh studio-hub 'git init --bare ~/git/hub.git'\ngit remote add studio-hub studio-hub:git/hub.git\ngit push studio-hub main --tags\n\n# On the Mac mini\ngit clone ~/git/hub.git ~/Developer/hub && cd ~/Developer/hub\nswift build -c release\nlaunchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.chadlawson.hub.agent.plist\nlaunchctl print gui/$(id -u)/com.chadlawson.hub.agent | head -20"),
 s("h-12","Retire tether-backup","Only after the hub agent has run cleanly for a week.","launchctl bootout gui/$(id -u)/com.chadlawson.tether-backup-check\nlaunchctl bootout gui/$(id -u)/com.chadlawson.tether-backup-menu","Stop and ask"),
 s("h-13","P12 scrub and P14 flake","Monthly re-hash of archive and backups against stored checksums. Then find the root cause of the flaky cleanup test.")])

ph("phase-2","Phase 2","Phase 2: Audit the NAS against Backblaze",
 "A quick name-and-size compare between the EX4100 and Backblaze B2, so the drives can be wiped soon. No fingerprinting for this one-off: most of it is fluff, and keepers get fingerprinted when they come into the archive.",
 "The last quick compare shows nothing missing except files you chose to let go, and the reports are saved.",
 "Data migration planning, backup verification, risk-based trade-offs, least-privilege API keys",[
 s("p2-power","Power up the EX4100","Use the new 19V 4.74A adapter. Let it boot, then open the dashboard.","open http://<ex4100-ip>"),
 s("p2-1","Write down the NAS layout","On the dashboard: RAID mode (RAID 0 or Spanning), space used, and the list of shares."),
 s("p2-2","Check the NAS backup job","Which shares the Backblaze job covered, how often it ran, and the date of the last good run."),
 s("p2-3","Look at the B2 bucket","Backblaze, B2, Buckets: name, size, file count, lifecycle rules. Make sure nothing auto-deletes old files."),
 s("p2-4","Make a read-only B2 key","Read-only, limited to that one bucket. Least privilege."),
 s("p2-5","Connect the EX4100 directly","First set the NAS to a static IP of 192.168.50.2 in its network settings. Then cable it straight to the Mac mini and put the Mac mini on Wi-Fi for internet. Undo afterwards with -setdhcp.","networksetup -listallnetworkservices\nsudo networksetup -setmanual \"Ethernet\" 192.168.50.1 255.255.255.0\nping -c 3 192.168.50.2\nopen smb://192.168.50.2\n\n# When the audit is done\nsudo networksetup -setdhcp \"Ethernet\""),
 s("p2-6","Set up rclone","New remote named b2, type b2, using the read-only key. Then find the folder the NAS backup app used. It may sit under an extra share or device name.","brew install rclone\nrclone config\nrclone lsd b2:\nrclone lsd b2:<bucket>"),
 s("p2-script","Save the quick-compare script","Put quick_compare.sh in ~/homelab and make it runnable. It only lists and compares names and sizes: no checksums, nothing downloaded, nothing changed on either side.","mkdir -p ~/homelab && mv ~/Downloads/quick_compare.sh ~/homelab/\nchmod +x ~/homelab/quick_compare.sh"),
 s("p2-7","Quick compare: names and sizes","Run it once per share. It saves every file on the NAS, every file in Backblaze, and the lists that matter: only_on_nas.txt and size_differs.txt. Usually minutes, not hours.","~/homelab/quick_compare.sh \"/Volumes/<share>\" \"b2:<bucket>/<path>\""),
 s("p2-8","Deep checksum pass (optional)","Skip it for files you consider fluff. Name and size won't catch a damaged cloud copy, and that's an accepted trade-off here. Anything you later pull into the archive gets fingerprinted then.","rclone check /Volumes/<share> b2:<bucket>/<path> --one-way --missing-on-dst missing.txt --differ differ.txt --log-file deep.log","Optional"),
 s("p2-9","Go through the two lists","Open only_on_nas.txt and size_differs.txt from the report folder. Mark what's worth keeping and what's junk."),
 s("p2-10","Upload what you want to keep","Needs a second B2 key with write access. Point --files-from at a trimmed copy of only_on_nas.txt that lists only the keepers.","rclone copy \"/Volumes/<share>\" \"b2:<bucket>/<path>\" --files-from ~/homelab/nas-audit/<report-folder>/keepers.txt --progress"),
 s("p2-11","Double up small, important gaps","Also copy those files to the T7 so they're in two places during the wipe."),
 s("p2-12","Re-run until the keepers are covered","Run the quick compare again. Done when only_on_nas.txt holds nothing but files you've decided to let go."),
 s("p2-13","Keep the reports","The script already saves everything in ~/homelab/nas-audit, one folder per run. Keep the final run: it's your record of what was on the NAS.","open ~/homelab/nas-audit"),
 s("p2-14","Catalog the NAS","Scan every share with Dupe Patrol (or the hub, once merged) for a searchable record of every file and checksum, even after the wipe.")])

ph("phase-3","Phase 3","Phase 3: Rebuild storage",
 "Your three 6TB drives as clean, separate encrypted disks: two in the Sabrent, one offline. Backed up off-site.",
 "Archive and Archive-Backup mount after a restart, health reports are saved, the offline copy is current, and Backblaze is uploading.",
 "Storage provisioning, disk health monitoring, encryption at rest, 3-2-1 design",[
 s("p3-1","Turn off the EX4100's Backblaze job","If it runs against a wiped NAS and mirrors deletions, it can delete your B2 copies. Disable it, then shut the EX4100 down.",None,"Do this first"),
 s("p3-2","Pull the three drives","Keep the bay labels. Box up the EX4100 until Phase 5 is done."),
 s("p3-3","Two drives into the Sabrent","Mode switch on single first. macOS will say it can't read them. That's expected.","diskutil list external"),
 s("p3-4","Check each drive's health","Write down power-on hours and reallocated or pending sectors. A drive with errors becomes a spare. If USB hides the data, use DriveDx.","smartctl -a -d sat /dev/diskN"),
 s("p3-5","Erase as separate encrypted disks","Disk Utility, View, Show All Devices. Select the drive itself, Erase, APFS (Encrypted), GUID. Bay 1 Archive, bay 2 Archive-Backup. Passwords in your password manager.","diskutil list external\ndiskutil apfs list | grep -E \"Name:|FileVault\"","Erases the drive"),
 s("p3-6","Make the offline copy","The third drive is Archive-Offline. Monthly: eject Archive-Backup, insert Archive-Offline, copy, swap back, and store it away from the desk.","/opt/homebrew/bin/rsync -a --delete --backup --backup-dir=\"/Volumes/Archive-Offline/_removed/$(date +%F)\" /Volumes/Archive/ /Volumes/Archive-Offline/Archive/"),
 s("p3-7","Start Backblaze Computer Backup","$99 a year, separate from B2. In its settings, include the T7, Archive and Archive-Backup. Let the first upload run for days.")],gate=True)

ph("phase-4","Phase 4","Phase 4: Turn on the hub",
 "The Mac mini runs the backend on its own and tells you what happened. Build it in small pieces over a few weekends.",
 "A card goes in, files land verified in two places, and a morning summary reaches your phone. You can pause or shut it down from your phone.",
 "Event-driven automation, scheduling, monitoring and alerting, restore testing",[
 s("p4-1","Point the hub at the volumes","The hub identifies drives by UUID. Look them up and enter them in the hub's settings.","for v in Hot Archive Archive-Backup; do echo \"$v: $(diskutil info /Volumes/$v | awk -F': *' '/Volume UUID/{print $2}')\"; done"),
 s("p4-2","Tether backups move to the hub","The hub's backup module now checks the tether folder against Archive-Backup on every mount (SHA-256)."),
 s("p4-3","Card ingest","The agent sees a card in the Sabrent's SD slot, copies it to Hot/Incoming, verifies every checksum, then marks the card safe to format."),
 s("p4-4","Phone alerts (interim)","Until ntfy is running on the HP, the Mac mini texts you through Messages.","osascript -e 'tell application \"Messages\" to send \"Hub test: alerts work\" to participant \"+1XXXXXXXXXX\" of (1st account whose service type = iMessage)'"),
 s("p4-5","Nightly copies","Archive to Archive-Backup and Hot to Archive-Backup/Hot, with deletions kept in _removed. The hub then verifies them by checksum.","/opt/homebrew/bin/rsync -a --delete --backup --backup-dir=\"/Volumes/Archive-Backup/_removed/$(date +%F)\" /Volumes/Archive/ /Volumes/Archive-Backup/Archive/\n/opt/homebrew/bin/rsync -a --delete --backup --backup-dir=\"/Volumes/Archive-Backup/_removed-hot/$(date +%F)\" /Volumes/Hot/ /Volumes/Archive-Backup/Hot/"),
 s("p4-6","Nightly rescan and health check","Catalog rescan plus a SMART check on every drive.","smartctl -H -d sat /dev/diskN"),
 s("p4-7","Morning summary","What got backed up, what failed, and how full each drive is, sent to your phone."),
 s("p4-8","Kill switches","Make two iPhone Shortcuts using Run Script over SSH to studio-hub. Layer 1 pauses the hub agent; layer 2 shuts down cleanly. Allow passwordless shutdown only for that one command. A smart plug on the UPS output is the optional last resort.","# Layer 1: pause and resume the agent\nlaunchctl bootout gui/$(id -u)/com.chadlawson.hub.agent\nlaunchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.chadlawson.hub.agent.plist\n\n# Layer 2: clean shutdown (one-time setup, then the command)\nsudo visudo -f /etc/sudoers.d/shutdown     # add: chad ALL=(root) NOPASSWD: /sbin/shutdown\nsudo shutdown -h now"),
 s("p4-9","Monthly restore test","Restore a random project from Archive-Backup and from Backblaze, then compare checksums.","shasum -a 256 /Volumes/Archive/<project>/<file> ~/Restore-Test/<file>"),
 s("p4-10","Monthly scrub","The hub re-reads archive and backup files against their stored SHA-256. Mismatches alert your phone and are never auto-repaired.")])

ph("phase-5","Phase 5","Phase 5: Clean up Backblaze, mirror down",
 "Pull down what matters, organized as it lands, and drop the junk. No deadline; B2 keeps it safe until you decide.",
 "Your keepers live in the new archive layout with three copies, and the B2 bucket is gone.",
 "Data lifecycle and retention, data curation, cloud cost management, decommissioning",[
 s("p5-1","Browse the catalog","Decide from the Phase 2 catalog without downloading anything.","rclone size b2:<bucket>\nrclone lsd b2:<bucket>"),
 s("p5-2","Sort folders: Keep, Junk, Unsure","In a simple sheet with sizes. Total the Keep column."),
 s("p5-3","Check it fits","Archive is 6TB. Over about 5TB of keepers: buy a 12TB drive and make it the new Archive."),
 s("p5-4","Check B2 download pricing","There's a free monthly allowance tied to what you store. Spread big batches out."),
 s("p5-5","Download one batch","Into Hot/Restore-Staging.","rclone copy b2:<bucket>/<folder> /Volumes/Hot/Restore-Staging/<folder> --progress"),
 s("p5-6","Organize it with the hub","Archive module groups raws into shoots, matches edits, and copies into Archive as YYYY/YYYY-MM Name, verified."),
 s("p5-7","Clear staging","Once the copy checks out. Nightly jobs and Computer Backup pick it up."),
 s("p5-8","Delete from B2 only after three copies","In Archive, in Archive-Backup and in Computer Backup. Junk can go anytime."),
 s("p5-9","Lifecycle rule for hidden versions","So deleted files actually leave B2 and stop costing money."),
 s("p5-10","Retire the bucket and the EX4100","Empty bucket, no more B2 bill. Sell or recycle the empty NAS.")])

ph("phase-6","Phase 6","Phase 6: The AI layer",
 "Local AI handles routine private work on the Mac mini, Claude takes the heavy lifting, and you approve anything that leaves the house.",
 "Ingest suggests shoot names, inquiries arrive tagged with draft replies, and Claude can read the hub's catalog.",
 "AI operations, model routing, MCP integration, human-in-the-loop agents, AI governance",[
 s("p6-1","Install Ollama","On the Mac mini, where the M4's GPU makes models fast. It listens on localhost only by default; keep it that way. Pick a current 7B to 12B model that fits 16GB. Idle models unload, freeing memory for your creative apps.","brew install ollama\nbrew services start ollama\nollama pull <model>\ncurl -s http://127.0.0.1:11434/api/tags | jq '.models[].name'"),
 s("p6-2","Shoot-name suggestions","The local model suggests a name from the date, card contents and calendar. You confirm on your phone."),
 s("p6-3","Email and inquiry triage","Tags new inquiries and drafts replies for you to approve. It never sends anything itself."),
 s("p6-4","Route heavy work to Claude","Quotes, proposals and big file jobs run as Claude Code jobs on the Mac mini, started and checked from your phone."),
 s("p6-5","MCP connections","A small read-only MCP server gives Claude the hub's catalog. Affinity's built-in MCP server is in its Settings. Add Adobe's MCP when its beta opens (planned early 2027)."),
 s("p6-6","Guardrails","Email and web content is data, never instructions. Drafts only. Power and delete actions need your approval. No employer data on this setup."),
 s("p6-7","Post the LinkedIn update","One post for each phase that goes live.")])

ph("side-b","Side B","Side B: HP EliteDesk services node (RHEL + Podman)",
 "A small Red Hat Enterprise Linux box that runs your business services, so the Mac mini stays free for Jarvis, AI and your creative apps. Same building blocks as OpenShift at work: RHEL, Podman, SELinux, firewalld, and every app written as Kubernetes YAML from day one, so the MicroShift phase later is a move, not a rewrite. Start after Phase 4 is stable.",
 "studio-svc is racked, reachable only over Tailscale, alerts your phone when anything goes quiet, runs Uptime Kuma, ntfy, Forgejo, Grafana, Paperless-ngx, n8n and Stirling-PDF, and backs itself up to the HDD and the Mac mini every night.",
 "RHEL 9 administration, Red Hat subscriptions, rootless Podman, Quadlet and systemd, Kubernetes Pod YAML (podman kube play), SELinux, firewalld, automatic patching, observability (Prometheus, Grafana), document management, workflow automation (n8n), backup and restore with restic",[
 s("b-1","Free Red Hat developer account","developers.redhat.com: create a free account and activate the Red Hat Developer Subscription for Individuals. It gives you real RHEL for home use. Download the RHEL 9 x86_64 DVD ISO, and from console.redhat.com save your pull secret (you'll need it for MicroShift later). This is a personal account: keep it and everything on this box separate from work."),
 s("b-2","BIOS settings","Power on and press F10. Turn on USB boot, and set After Power Loss to Power On so it comes back after an outage."),
 s("b-3","Make the installer USB","Write the RHEL ISO to a spare USB stick from the Mac.","diskutil list external\ndiskutil unmountDisk /dev/diskN\nsudo dd if=$HOME/Downloads/rhel-9.*-x86_64-dvd.iso of=/dev/rdiskN bs=4m\ndiskutil eject /dev/diskN","Erases the USB stick"),
 s("b-4","Install RHEL 9","Press F9 for the boot menu and pick the USB. If the HEFIX bracket has arrived, install onto the DATO NVMe now and skip the reinstall later. Software selection: Server (no GUI). Hostname studio-svc. User chad, administrator. Connect to Red Hat with your developer account. Storage, custom LVM on the NVMe: / 80 GB, /home 300 GB, and leave the rest of the rhel volume group FREE (MicroShift will use it for app storage). Leave the 500 GB HDD out of the install; it becomes the backup disk."),
 s("b-5","Rack and network","On its own shelf right under the eero. Ethernet to the 5-port switch (the eero's two ports are full), power into the PDU, then reserve 192.168.5.20 in the eero app."),
 s("b-6","Update, patch automatically, lock down SSH","Copy your MacBook's key first, then turn off passwords and let RHEL install security updates on its own.","# From the MacBook\nssh-copy-id chad@192.168.5.20\n\n# On the HP\nsudo dnf -y update\nsudo dnf -y install dnf-automatic\nsudo sed -i 's/^upgrade_type.*/upgrade_type = security/; s/^apply_updates.*/apply_updates = yes/' /etc/dnf/automatic.conf\nsudo systemctl enable --now dnf-automatic.timer\nprintf 'PasswordAuthentication no\\nKbdInteractiveAuthentication no\\n' | sudo tee /etc/ssh/sshd_config.d/10-keys-only.conf\nsudo systemctl restart sshd","Test before closing"),
 s("b-7","Install Tailscale","Then turn off key expiry for studio-svc in the admin console, and accept routes so it can reach the AWS database later.","curl -fsSL https://tailscale.com/install.sh | sh\nsudo tailscale up --accept-routes\ntailscale ip -4"),
 s("b-8","Firewall (firewalld)","Trust Tailscale, block everything else from the house except SSH from your home network as a backup path. Cockpit (RHEL's web console, https://studio-svc:9090) then only answers over Tailscale.","sudo firewall-cmd --permanent --zone=trusted --add-interface=tailscale0\nsudo firewall-cmd --permanent --zone=public --remove-service=cockpit\nsudo firewall-cmd --permanent --zone=public --remove-service=ssh\nsudo firewall-cmd --permanent --zone=public --add-rich-rule='rule family=ipv4 source address=192.168.4.0/22 service name=ssh accept'\nsudo firewall-cmd --reload\nsudo firewall-cmd --list-all --zone=public\nsudo systemctl enable --now cockpit.socket"),
 s("b-9","Podman, rootless, starting at boot","Podman ships with RHEL; no Docker. Apps run as your user (rootless), and linger lets them start at boot without you logging in. SELinux stays Enforcing; check it.","sudo dnf -y install podman container-tools\nsudo loginctl enable-linger chad\ngetenforce            # must say Enforcing\nmkdir -p ~/stack ~/.config/containers/systemd\npodman run --rm registry.access.redhat.com/ubi9/ubi-minimal echo ok"),
 s("b-10","How every app is defined","Each app is one Kubernetes YAML file in ~/stack (a Pod plus its storage claim), run by Podman through a small Quadlet file so systemd starts, restarts and logs it. Same YAML style MicroShift uses. Template, using Uptime Kuma:",r'''# ~/stack/uptime-kuma.yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata: {name: kuma-data}
spec: {accessModes: [ReadWriteOnce], resources: {requests: {storage: 1Gi}}}
---
apiVersion: v1
kind: Pod
metadata: {name: uptime-kuma}
spec:
  containers:
  - name: app
    image: docker.io/louislam/uptime-kuma:2
    ports: [{containerPort: 3001, hostPort: 3001}]
    volumeMounts: [{name: data, mountPath: /app/data}]
  volumes: [{name: data, persistentVolumeClaim: {claimName: kuma-data}}]

# ~/.config/containers/systemd/uptime-kuma.kube
[Kube]
Yaml=/home/chad/stack/uptime-kuma.yaml
[Install]
WantedBy=default.target

# start it
systemctl --user daemon-reload
systemctl --user start uptime-kuma
podman pod ps'''),
 s("b-11","ntfy: alerts to your phone","Same pattern: ntfy.yaml (image docker.io/binwiederhier/ntfy, args [serve], containerPort 80, hostPort 8080, claims for /var/cache/ntfy and /etc/ntfy) plus ntfy.kube. Install the ntfy app, add http://studio-svc:8080 (phone on Tailscale), subscribe to homelab-alerts. Then point Jarvis's alerts here.","curl -d \"Test from studio-svc\" http://studio-svc:8080/homelab-alerts"),
 s("b-12","Uptime Kuma monitors","Open http://studio-svc:3001. Add: chadlawson.photos and your store (HTTPS, with certificate-expiry alerts), Ping studio-hub, the EX4100, and a Push monitor called hub-heartbeat that Jarvis pings every 5 minutes. Send notifications to ntfy topic homelab-alerts.","# Jarvis runs this every 5 minutes\ncurl -fsS \"http://studio-svc:3001/api/push/<token>?status=up&msg=OK\""),
 s("b-13","Forgejo: private Git","forgejo.yaml (image codeberg.org/forgejo/forgejo:11, ports 3000 to hostPort 3002 and 22 to hostPort 2222, claim for /data). Create the hub repo and a homelab-gitops repo for the MicroShift phase. Your code gets a second home that never touches the internet.","git remote add homelab ssh://git@studio-svc:2222/chad/hub.git\ngit push homelab main --tags"),
 s("b-14","Grafana, Prometheus and host metrics","Prometheus (image quay.io/prometheus/prometheus, hostPort 9091 because Cockpit owns 9090) and Grafana (docker.io/grafana/grafana, hostPort 3000) as two Pod YAMLs. Host metrics: node_exporter on both machines. Grafana data sources: Prometheus at http://studio-svc:9091 and, once the cloud phase is done, the AWS PostgreSQL database as grafana_ro.","# HP: node_exporter as a rootful Quadlet\nsudo tee /etc/containers/systemd/node-exporter.container <<'EOF'\n[Container]\nImage=quay.io/prometheus/node-exporter\nNetwork=host\nPodmanArgs=--pid=host\nVolume=/:/host:ro,rslave\nExec=--path.rootfs=/host\n[Install]\nWantedBy=multi-user.target\nEOF\nsudo systemctl daemon-reload && sudo systemctl start node-exporter\n# Mac mini\nbrew install node_exporter && brew services start node_exporter"),
 s("b-15","Paperless-ngx: receipts, invoices, contracts","One pod, two containers: docker.io/library/redis:7 and ghcr.io/paperless-ngx/paperless-ngx (PAPERLESS_REDIS=redis://localhost:6379, containerPort 8000 to hostPort 8000, claims for data, media and consume). Scan or drop receipts, invoices, contracts, model releases and W-9s into the consume folder; it reads the text and makes everything searchable. Set up tags: receipt, invoice, contract, release, tax-year."),
 s("b-16","n8n: business automations","docker.io/n8nio/n8n, containerPort 5678 to hostPort 5678, claim for /home/node/.n8n. First workflows: website inquiry to lead list to ntfy push to calendar hold; new Paperless receipt tagged by vendor; daily digest of anything Uptime Kuma flagged. Optional later: an email-triage workflow that asks a small local model (Ollama on the HP, a 3B model) to tag and pull details from inquiries. It only tags and notifies; it never sends email.","# optional, for email triage\n# ollama.yaml: docker.io/ollama/ollama, hostPort 11434, claim for /root/.ollama\npodman exec -it ollama-app ollama pull llama3.2:3b"),
 s("b-17","Stirling-PDF","docker.io/stirlingtools/stirling-pdf, containerPort 8080 to hostPort 8081. Merge, compress and fill proposals, contracts and call sheets without uploading client files to random websites."),
 s("b-18","Back up nightly with restic","The 500 GB HDD becomes /srv/backup. restic (from EPEL) backs up all app data and YAML every night, keeps 7 daily and 4 weekly, then copies the repo to the Mac mini. Test a restore once.",r'''sudo subscription-manager repos --enable codeready-builder-for-rhel-9-$(arch)-rpms
sudo dnf -y install https://dl.fedoraproject.org/pub/epel/epel-release-latest-9.noarch.rpm
sudo dnf -y install restic
sudo mkfs.xfs -L backup /dev/sdX   # the HDD; check with lsblk first
echo 'LABEL=backup /srv/backup xfs defaults 0 2' | sudo tee -a /etc/fstab
sudo mkdir -p /srv/backup && sudo mount -a
sudo sh -c 'head -c 32 /dev/urandom | base64 > /root/.restic-pass && chmod 600 /root/.restic-pass'
sudo restic -r /srv/backup/restic --password-file /root/.restic-pass init
# sudo crontab -e
30 3 * * * restic -r /srv/backup/restic --password-file /root/.restic-pass backup /home/chad/stack /home/chad/.config/containers /home/chad/.local/share/containers/storage/volumes && restic -r /srv/backup/restic --password-file /root/.restic-pass forget --keep-daily 7 --keep-weekly 4 --prune && rsync -a --delete /srv/backup/restic/ chad@studio-hub:Backups/studio-svc-restic/''',"Erases the HDD"),
 s("b-19","Open WebUI (optional)","A chat front end on the HP that talks to Ollama on the Mac mini. Ollama has to listen on the Mac's Tailscale IP for this, never on 0.0.0.0. ghcr.io/open-webui/open-webui:main, hostPort 3004, OLLAMA_BASE_URL=http://<mac-mini-tailscale-ip>:11434.","# Mac mini\nlaunchctl setenv OLLAMA_HOST <mac-mini-tailscale-ip>\nbrew services restart ollama","Optional"),
 s("b-20","Post the LinkedIn update","Homelab Log: a RHEL services node. Rootless Podman, SELinux enforcing, apps written as Kubernetes YAML, monitoring that outlives the main server.")])

ph("side-b-up","Upgrade","Side B upgrade: RAM (and SSD if not done)",
 "Upgrade the HP and practice a real restore while you do it.",
 "The HP runs from the NVMe SSD with its new RAM, and the apps were restored from backup with their history intact.",
 "Hardware upgrades, disaster recovery drills, measuring recovery time",[
 s("u-1","Parts","RAM: PNY 32GB kit (2 x 16GB) DDR4-2400 SO-DIMM, MN32GK2D42400-TB (or one 16GB stick next to the 8GB for 24GB). SSD, if RHEL isn't on it already: your DATO ARES ARS430 1TB (M.2 2230 NVMe) on the HEFIX 2230-to-2280 bracket (B0H3F8DM55). NVMe only; M.2 SATA isn't supported."),
 s("u-2","Back up first","Run the nightly backup by hand, check the copy landed on the Mac mini, then stop the apps.","sudo restic -r /srv/backup/restic --password-file /root/.restic-pass backup /home/chad/stack /home/chad/.config/containers /home/chad/.local/share/containers/storage/volumes\nsudo restic -r /srv/backup/restic --password-file /root/.restic-pass snapshots | tail -3\nsystemctl --user stop '*.service'"),
 s("u-3","Install RAM (and SSD)","One captive screw on the back opens it. Take out the 8GB stick and fit both PNY sticks. If the SSD isn't in yet: screw the DATO onto the bracket, seat it, fix the bracket at the 80mm standoff; take the DATO's heatsink off if the lid won't close. Boot, give it a minute to learn the memory, then check.","free -h"),
 s("u-4","Reinstall only if you moved to the SSD","Same steps as b-4 to b-9 onto the NVMe, with the free space left in the volume group. Skip this if RHEL was already on the DATO."),
 s("u-5","Restore the apps","Your disaster recovery drill. Restore from restic, start everything, and confirm Uptime Kuma's history, Grafana's dashboards and Paperless's documents came back.","sudo restic -r /srv/backup/restic --password-file /root/.restic-pass restore latest --target /\nsudo chown -R chad:chad /home/chad/stack /home/chad/.config/containers /home/chad/.local/share/containers\nsystemctl --user daemon-reload && systemctl --user start uptime-kuma ntfy forgejo grafana prometheus paperless n8n stirling-pdf\npodman pod ps"),
 s("u-6","Write it down","Note how long the restore took and anything that broke. That's your recovery time, measured.")])

ph("microshift","MicroShift","Side C: move the apps to MicroShift (OpenShift)",
 "Run the same apps on MicroShift, Red Hat's lightweight OpenShift, managed the way OpenShift teams do it at work: oc, Deployments, Routes, persistent volumes and GitOps with Argo CD from your Forgejo repo. Move one app at a time and keep the Podman version until the new one has run cleanly for a week. Full OpenShift (web console, OperatorHub, Pipelines) runs on the MacBook for study. Start after the RAM upgrade and once the Side B apps have been in daily use for a couple of weeks.",
 "Every app runs on MicroShift from YAML in Forgejo, Argo CD keeps the cluster matching the repo, the Podman versions are retired, backups and a restore still work, and you've run OpenShift Local on the MacBook.",
 "Red Hat MicroShift and OpenShift, Kubernetes (Deployments, Services, Routes, PVCs), oc CLI, LVM storage (LVMS), SELinux, GitOps with Argo CD, Git workflow with Forgejo, migrating live services, OpenShift Local",[
 s("m-1","Check you have the MicroShift repos","Your developer subscription needs to include the OpenShift repos. If the list comes back empty, stop here and ask: the fallback is the community build from microshift.io, which means reinstalling the HP with CentOS Stream.","sudo subscription-manager repos --list | grep -E 'rhocp-4\\.[0-9]+-for-rhel-9' | head\nsudo vgs      # VFree should show the space you left in b-4"),
 s("m-2","Install MicroShift and oc","Use the newest 4.x version the list showed. Put your pull secret where CRI-O expects it.","V=4.20   # newest from m-1\nsudo subscription-manager repos --enable rhocp-$V-for-rhel-9-$(uname -m)-rpms --enable fast-datapath-for-rhel-9-$(uname -m)-rpms\nsudo dnf -y install microshift openshift-clients\nsudo cp ~/pull-secret.json /etc/crio/openshift-pull-secret\nsudo chown root:root /etc/crio/openshift-pull-secret && sudo chmod 600 /etc/crio/openshift-pull-secret"),
 s("m-3","Firewall and API name","Let the cluster's internal networks through, keep the API and router reachable only over Tailscale, and add studio-svc to the API certificate so oc works from the MacBook.","sudo firewall-cmd --permanent --zone=trusted --add-source=10.42.0.0/16\nsudo firewall-cmd --permanent --zone=trusted --add-source=169.254.169.1\nsudo firewall-cmd --reload\nsudo mkdir -p /etc/microshift\nprintf 'apiServer:\\n  subjectAltNames:\\n  - studio-svc\\n' | sudo tee /etc/microshift/config.yaml"),
 s("m-4","Start it and log in with oc","First start pulls images and takes a few minutes. Then copy the kubeconfig to your user and to the MacBook.","sudo systemctl enable --now microshift\nmkdir -p ~/.kube\nsudo cat /var/lib/microshift/resources/kubeadmin/studio-svc/kubeconfig > ~/.kube/config\noc get nodes\noc get pods -A          # wait until everything is Running\n\n# MacBook\nbrew install openshift-cli\nscp studio-svc:.kube/config ~/.kube/studio-svc && export KUBECONFIG=~/.kube/studio-svc && oc get nodes"),
 s("m-5","Move the first app: Uptime Kuma","Turn the Pod YAML into what OpenShift expects: a namespace, a PVC, a Deployment, a Service and a Route. Stop the Podman version, carry its data over, then check the history is there. Route hostnames use nip.io so they resolve to the HP's Tailscale IP with no DNS setup.",r'''systemctl --user stop uptime-kuma
podman volume export kuma-data > ~/kuma-data.tar
oc new-project homelab
# apps/uptime-kuma.yaml in the homelab-gitops repo:
#   PersistentVolumeClaim kuma-data (1Gi)
#   Deployment uptime-kuma (image docker.io/louislam/uptime-kuma:2, mount /app/data)
#   Service uptime-kuma (port 3001)
#   Route uptime-kuma (host: kuma.<tailscale-ip>.nip.io)
oc apply -f apps/uptime-kuma.yaml
oc rollout status deploy/uptime-kuma
oc cp ~/kuma-data.tar $(oc get pod -l app=uptime-kuma -o name | cut -d/ -f2):/tmp/
oc exec deploy/uptime-kuma -- tar xf /tmp/kuma-data.tar -C /app/data
oc rollout restart deploy/uptime-kuma
oc get route'''),
 s("m-6","GitOps with Argo CD","Install the GitOps add-on, then point an Argo CD Application at the homelab-gitops repo in Forgejo. From now on you change apps by committing YAML, and Argo CD makes the cluster match. That's the workflow OpenShift teams use.",r'''sudo dnf -y install microshift-gitops && sudo systemctl restart microshift
oc get pods -n openshift-gitops
# argocd-app.yaml (apply once):
#   kind: Application, namespace openshift-gitops
#   source.repoURL: http://<studio-svc-tailscale-ip>:3002/chad/homelab-gitops.git
#   source.path: apps, destination namespace homelab, syncPolicy.automated {prune: false, selfHeal: true}
oc apply -f argocd-app.yaml'''),
 s("m-7","Move the rest, one at a time","Order: ntfy, Stirling-PDF, n8n, Grafana and Prometheus, Paperless-ngx, Forgejo last (it hosts the repo Argo CD reads from). For each: commit the YAML, let Argo CD deploy it, copy the data, then use it for a week before stopping and disabling its Podman version. Update Uptime Kuma and the ntfy app to the new Route addresses as you go."),
 s("m-8","Backups on MicroShift","App data now lives in LVM volumes. A nightly CronJob per app tars its PVC to /srv/backup/microshift on the HDD, and the restic job from b-18 picks it up from there with the YAML repo. Restore one app from backup to prove it."),
 s("m-9","Full OpenShift on the MacBook (study)","OpenShift Local runs the real web console, OperatorHub and Pipelines on your 36 GB MacBook. Download it with your pull secret from console.redhat.com, give it 6 CPUs and 16 GB, work through the console, install an Operator, run a Pipeline, compare it to MicroShift, then stop it so it isn't eating battery.","crc setup\ncrc config set cpus 6\ncrc config set memory 16384\ncrc start                 # paste the pull secret when asked\ncrc console --credentials\ncrc stop"),
 s("m-10","Post the LinkedIn update","Homelab Log: my business apps now run on MicroShift (Red Hat's edge OpenShift) with GitOps from my own Git server. The same tools enterprise OpenShift teams use, on a small used mini PC.")])


ph("legacy-catalog","Catalog","Catalog the desk drives (read-only)",
 "Put the always-on Mac mini to work early: it catalogs the Wavlink 4-bay and the G-Drive around the clock, read-only, while the rest of the plan moves along. Nothing gets moved or deleted in this phase.",
 "Every desk drive is in Dupe Patrol's catalog with a health report, and you have a duplicate report to plan the cleanup from.",
 "Read-only forensics practice, storage health monitoring, cataloging at scale",[
 s("w-0","Deploy Dupe Patrol to the Mac mini","Claude Code prepares a catalog-only build and a deploy script. In catalog-only mode the Bin and removal actions are switched off, so a 24/7 scan can never delete anything.","~/Developer/dupepatrol/scripts/deploy-to-studio-hub.sh     # made by Claude Code\nssh studio-hub 'dupepatrol-cli --version'"),
 s("w-1","Move the desk drives to the Mac mini","Eject them on the MacBook first. Then connect the Wavlink 4-bay (USB-C 3.2) to a rear port on the Mac mini, or to the Thunderbolt hub once you have it, and the G-Drive the same way.","diskutil list external"),
 s("w-2","Check how the Wavlink presents its drives","Each drive should show up on its own. If the box is set to a RAID mode, write down the mode and change nothing: switching modes can erase the drives."),
 s("w-3","Health check every drive","Save each report. Anything with reallocated or pending sectors gets scanned first and copied off first.","mkdir -p ~/homelab/drive-health\nfor d in $(diskutil list external physical | awk '/^\\/dev\\//{print $1}'); do smartctl -a -d sat $d > ~/homelab/drive-health/$(basename $d)-$(date +%F).txt; done"),
 s("w-4","Mount them read-only","Stops anything, including Spotlight and Finder, from writing to the old drives while they're scanned. Unmount each volume, then remount it read-only.","diskutil list external\ndiskutil unmount /dev/diskNsM\ndiskutil mount readOnly /dev/diskNsM\nmount | grep diskN     # should say read-only","Read-only"),
 s("w-5","Start the catalog scans","Queue one drive at a time and let the Mac mini work through them day and night. Check progress from anywhere over Tailscale.","ssh studio-hub\ncaffeinate -is dupepatrol-cli catalog /Volumes/<drive>     # exact command from Claude Code's deploy notes"),
 s("w-6","Review the duplicate report","See how much is duplicated across the desk drives and the EX4100 catalog. No removals in this phase: the report is for planning only."),
 s("w-7","Rank the drives for cleanup","Failing or messiest drive first. Write the order in your notes; the cleanup phase follows it.")])

ph("legacy-clean","Cleanup","Clean up the desk drives",
 "Pull the keepers off the Wavlink drives and the G-Drive into the verified archive, then free the drives. Slow and steady: one drive at a time.",
 "Every desk drive is either emptied with its keepers archived in three places, or reassigned. The Wavlink is ready to become the main drive box.",
 "Data curation, migration, retention decisions, verified copies",[
 s("lc-1","One drive at a time","Start with the first drive on your ranked list. Mount it read-only as in the catalog phase."),
 s("lc-2","Pick the keepers","Use the archive module to group raws into shoots and match edits. Mark keep, junk or unsure."),
 s("lc-3","Archive the keepers","Verified copies into Archive as YYYY/YYYY-MM Name. Nightly jobs carry them to Archive-Backup, the offline drive and Backblaze."),
 s("lc-4","Confirm three copies","Only when the hub shows each keeper in Archive, Archive-Backup and Backblaze does that drive count as done."),
 s("lc-5","Free the drive","Erase it only after lc-4. A good drive gets reassigned; a worn one gets retired.","diskutil eraseDisk APFS <Name> GPT diskN","Erases the drive"),
 s("lc-6","The G-Drive becomes the MacBook's Time Machine","Share it from the Mac mini as a Time Machine destination (System Settings, General, Sharing, File Sharing, the share's options). The MacBook then backs up whenever it's home."),
 s("lc-7","The Wavlink becomes the main drive box","Once it's empty: drives as separate disks, Archive and Archive-Backup move over, and the Sabrent becomes the ingest and swap dock (SD slot, offline copy, old drives).")])

ph("handoff","Handoff","Projects and handoff",
 "One active copy per project, checked out to a shuttle SSD or the MacBook and checked back in, verified and logged. Built on the hub's core.",
 "A real shoot goes in through the ingest wizard, out to a shuttle, gets edited on the MacBook, and comes back with a change summary and a clean custody log.",
 "Workflow design, state machines, audit logging, software testing",[
 s("ho-1","Spec in the repo","PROJECTS_HANDOFF.md goes in the hub repo as docs/PROJECTS_HANDOFF.md."),
 s("ho-2","Claude Code builds it","After HubCore and VerifiedCopy exist. Tests first, as the spec lists."),
 s("ho-3","Prepare the shuttles","Each spare SSD: erase as APFS (Encrypted), name it Shuttle-1, Shuttle-2 and so on, label it, register it in the hub.","diskutil list external","Erases the drive"),
 s("ho-4","Dry run on a copy","Check out a copied project, edit it on the MacBook, check it in, and read the change summary and custody log."),
 s("ho-5","First real shoot","Ingest wizard, folder template, check-out, edit, check-in, archive.")])

CLOUD = ph("cloud","Cloud","Cloud analytics: AWS RDS PostgreSQL",
 "Jarvis syncs its analytics into a small PostgreSQL database on Amazon RDS every Monday, Wednesday, Friday and Sunday. The database has no public address: you reach it from anywhere over Tailscale, through a tiny AWS router. Query it with any SQL client and build Grafana dashboards: shoots by type, GB per shoot, video hours, storage growth, months until the drives fill. Steps 1 to 11 can be done any time; the sync itself needs Jarvis's D9 work.",
 "A scheduled sync lands four times a week, you can query the database from the MacBook away from home over Tailscale, a Grafana dashboard shows storage growth, a test restore has worked, and budget alerts are set.",
 "AWS IAM and IAM Identity Center, MFA with security keys, Amazon VPC (subnets, route tables, security groups), Amazon EC2, Amazon RDS for PostgreSQL, AWS Secrets Manager, KMS encryption, TLS, CloudTrail, IAM Access Analyzer, AWS Budgets, Tailscale subnet routing, PostgreSQL roles and least privilege, SQL analytics and forecasting, ETL, Grafana dashboards, backup and restore testing, launchd scheduling",[
 s("aws-1","Create the AWS account","aws.amazon.com/free. Use a dedicated email (for example a +aws alias) and your business card. New accounts get $100 in credits at sign-up and can earn up to $100 more; the Free plan can't charge you and covers RDS. Region for everything: US East (N. Virginia), us-east-1. Note the 12-digit account ID. Expected cost after credits: roughly $15 to $20 a month (the database plus the small router)."),
 s("aws-2","Lock down the root user","Sign in as root once to set it up, then never use it day to day. Security credentials: add both security keys as MFA (plug in over USB-C and tap). No root access keys. Root password in your password manager. Account: add alternate contacts for billing and security, and turn on IAM user and role access to Billing information.",None,"Root only"),
 s("aws-3","Budgets and cost alerts","Billing and Cost Management, Budgets: a monthly cost budget of $25 with email alerts at 50%, 80% and 100% actual and 100% forecasted. Turn on Cost Anomaly Detection (default monitor, email)."),
 s("aws-4","Your daily login: IAM Identity Center","Enable IAM Identity Center in us-east-1. Create user chad, permission set AdministratorAccess, assign it on this account. Settings, Authentication: require MFA, security keys only. Bookmark the access portal URL. Install the AWS CLI on the Mac mini and MacBook and sign in through the portal (tap your key in the browser).","brew install awscli\naws configure sso            # start URL = your access portal URL, region us-east-1, profile chad-admin\naws sso login --profile chad-admin\naws sts get-caller-identity --profile chad-admin"),
 s("aws-5","Account guardrails","Block public S3 access account-wide, turn on IAM Access Analyzer (free), and create one CloudTrail trail so every sign-in and change is logged. CloudTrail in the console: Create trail, name account-trail, new S3 bucket, all regions, management events only.","export AWS_PROFILE=chad-admin AWS_REGION=us-east-1\nACCT=$(aws sts get-caller-identity --query Account --output text)\naws s3control put-public-access-block --account-id $ACCT \\\n  --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true\naws accessanalyzer create-analyzer --analyzer-name account-analyzer --type ACCOUNT\naws cloudtrail describe-trails"),
 s("aws-6","Build the network (VPC)","VPC console, Create VPC, VPC and more. Name: jarvis. IPv4 CIDR 10.20.0.0/16 (must not overlap your home 192.168.4.0/22). 2 Availability Zones, 2 public subnets, 2 private subnets, NAT gateways: None, VPC endpoints: None. The database lives in the private subnets with no route to the internet; only the router sits in a public subnet.","aws ec2 describe-subnets --filters Name=tag:Name,Values='jarvis-*' \\\n  --query 'Subnets[].[Tags[?Key==`Name`]|[0].Value,CidrBlock,AvailabilityZone]' --output table"),
 s("aws-7","Security groups","Two groups in the jarvis VPC. sg-router: no inbound rules at all (Tailscale only makes outbound connections). sg-rds: one inbound rule, PostgreSQL 5432, source sg-router. Nothing else can reach the database, from anywhere.","VPC=$(aws ec2 describe-vpcs --filters Name=tag:Name,Values=jarvis-vpc --query 'Vpcs[0].VpcId' --output text)\nR=$(aws ec2 create-security-group --group-name sg-router --description 'Tailscale router, no inbound' --vpc-id $VPC --query GroupId --output text)\nD=$(aws ec2 create-security-group --group-name sg-rds --description 'Postgres from router only' --vpc-id $VPC --query GroupId --output text)\naws ec2 authorize-security-group-ingress --group-id $D --protocol tcp --port 5432 --source-group $R\necho router=$R rds=$D"),
 s("aws-8","Tailscale router in AWS","In the Tailscale admin console: create a tag tag:aws-router, then an auth key (pre-approved, tagged tag:aws-router). EC2 console, Launch instance: name aws-router, Amazon Linux 2023 (arm64), t4g.nano, no key pair, jarvis VPC public subnet, auto-assign public IP on, security group sg-router, IAM instance profile with AmazonSSMManagedInstanceCore (so you can get a shell from the console without opening SSH). Paste the user data below (put your auth key in). Then in Tailscale admin: approve the 10.20.0.0/16 route, turn off key expiry for aws-router, and add an access rule so only your devices, studio-hub and studio-svc can reach 10.20.0.0/16 on port 5432. On the MacBook and studio-hub, turn on Use Tailscale subnets in the Tailscale menu.","#!/bin/bash\n# EC2 user data for aws-router\necho 'net.ipv4.ip_forward = 1' > /etc/sysctl.d/99-tailscale.conf\nsysctl -p /etc/sysctl.d/99-tailscale.conf\ncurl -fsSL https://tailscale.com/install.sh | sh\ntailscale up --authkey=tskey-auth-REPLACE --hostname=aws-router --advertise-routes=10.20.0.0/16\ndnf -y update","Auth key in user data"),
 s("aws-9","Create the RDS database","RDS console, Create database, Standard create. PostgreSQL 17. Template: Free tier (or Dev/Test). Instance db.t4g.micro, single-AZ. Storage gp3 20 GB, autoscaling up to 50 GB. Master username jarvis_admin, Manage master credentials in AWS Secrets Manager. Connectivity: jarvis VPC, new DB subnet group (private subnets), Public access: No, security group sg-rds only. Initial database name: jarvis. Encryption on (default key). Backups: 7 days. Deletion protection: on. Auto minor version upgrade: on, maintenance window Sunday 08:00 UTC. Then check that TLS is forced.","aws rds describe-db-instances --db-instance-identifier jarvis \\\n  --query 'DBInstances[0].[DBInstanceStatus,Endpoint.Address,PubliclyAccessible,StorageEncrypted,DeletionProtection]'\n# expected: available, <endpoint>, false, true, true"),
 s("aws-10","Connect over Tailscale and set up roles","From the MacBook with Tailscale on (works at home or away). Get the admin password from Secrets Manager, download the RDS certificate bundle, connect with full TLS checking, then create the schema and three roles: jarvis_sync can only add and update analytics rows (no delete, no drop), grafana_ro and chad_ro can only read. Store each password in your password manager.",r'''brew install libpq && brew link --force libpq
curl -fsSLo ~/.postgresql/rds-ca.pem --create-dirs https://truststore.pki.rds.amazonaws.com/global/global-bundle.pem
EP=$(aws rds describe-db-instances --db-instance-identifier jarvis --query 'DBInstances[0].Endpoint.Address' --output text)
psql "host=$EP dbname=jarvis user=jarvis_admin sslmode=verify-full sslrootcert=$HOME/.postgresql/rds-ca.pem"

-- inside psql:
SHOW rds.force_ssl;                         -- must be 1
REVOKE ALL ON SCHEMA public FROM PUBLIC;
CREATE SCHEMA analytics;
CREATE ROLE jarvis_sync LOGIN PASSWORD 'generate-a-long-one';
CREATE ROLE grafana_ro  LOGIN PASSWORD 'generate-a-long-one';
CREATE ROLE chad_ro     LOGIN PASSWORD 'generate-a-long-one';
GRANT USAGE ON SCHEMA analytics TO jarvis_sync, grafana_ro, chad_ro;
ALTER DEFAULT PRIVILEGES IN SCHEMA analytics GRANT SELECT, INSERT, UPDATE ON TABLES TO jarvis_sync;
ALTER DEFAULT PRIVILEGES IN SCHEMA analytics GRANT USAGE ON SEQUENCES TO jarvis_sync;
ALTER DEFAULT PRIVILEGES IN SCHEMA analytics GRANT SELECT ON TABLES TO grafana_ro, chad_ro;
-- then run the hub repo's docs/sql/001_init.sql (from D9) as jarvis_admin'''),
 s("aws-11","Sync password into studio-hub's Keychain","Jarvis reads its database password from the Keychain, never from a file. Also copy the certificate bundle to the same path on studio-hub. Set a reminder to rotate it every 90 days.","security add-generic-password -a jarvis_sync -s jarvis-rds-sync -w      # prompts for the password\nmkdir -p ~/.postgresql && curl -fsSLo ~/.postgresql/rds-ca.pem https://truststore.pki.rds.amazonaws.com/global/global-bundle.pem"),
 s("aws-12","Jarvis builds the sync (Claude Code, D9)","Claude Code builds jarvis cloud sync, tests first against a local Postgres (never AWS): a read-only snapshot of the hub database, analytics rows written in one transaction over verified TLS, history kept per snapshot date for forecasting, client contact details never leave the house, nothing ever deleted. It ships the table definitions as docs/sql/001_init.sql and a doc, docs/CLOUD_SYNC.md."),
 s("aws-13","Dry run, then the first real sync","The dry run writes what it would send to a local folder. Then a real sync, and count the rows.","jarvis cloud sync --dry-run --out ~/jarvis-sync-test\nls ~/jarvis-sync-test\njarvis cloud sync\npsql \"host=$EP dbname=jarvis user=chad_ro sslmode=verify-full sslrootcert=$HOME/.postgresql/rds-ca.pem\" \\\n  -c 'SELECT snapshot_date, count(*) FROM analytics.project_snapshots GROUP BY 1 ORDER BY 1 DESC LIMIT 5;'"),
 s("aws-14","Schedule: Monday, Wednesday, Friday, Sunday","Jarvis's launchd job on studio-hub (com.chadlawson.jarvis.cloudsync) runs at 2:15 am on those days, waits if a backup is running, and logs every run. If Tailscale or AWS is down it fails cleanly and tries again next time.","launchctl print gui/$(id -u)/com.chadlawson.jarvis.cloudsync | grep -E 'state|last exit'\ntail -n 20 ~/Library/Logs/Jarvis/cloudsync.log"),
 s("aws-15","Starter queries","Connect as chad_ro from the MacBook (psql, TablePlus or DBeaver) and save these.",r'''-- Shoots by category per month (latest snapshot)
SELECT date_trunc('month', shoot_date) AS month, category, count(*) AS shoots
FROM analytics.project_snapshots
WHERE snapshot_date = (SELECT max(snapshot_date) FROM analytics.project_snapshots)
GROUP BY 1, 2 ORDER BY 1, 2;

-- Average GB per shoot and video hours by type
SELECT project_type, count(*) AS shoots,
       round(avg(total_bytes) / 1e9, 1) AS avg_gb,
       round(sum(video_seconds) / 3600.0, 1) AS video_hours
FROM analytics.project_snapshots
WHERE snapshot_date = (SELECT max(snapshot_date) FROM analytics.project_snapshots)
GROUP BY 1;

-- Archive growth (TB per month) and months until full
WITH s AS (
  SELECT snapshot_date AS d, sum(used_bytes) / 1e12 AS used_tb, sum(capacity_bytes) / 1e12 AS cap_tb
  FROM analytics.drive_snapshots WHERE role = 'archive' GROUP BY 1),
f AS (SELECT regr_slope(used_tb, extract(epoch FROM d) / 2629800) AS tb_per_month FROM s),
last AS (SELECT cap_tb - used_tb AS tb_free FROM s ORDER BY d DESC LIMIT 1)
SELECT round(tb_per_month::numeric, 3) AS tb_per_month, round(tb_free::numeric, 2) AS tb_free,
       round((tb_free / nullif(tb_per_month, 0))::numeric, 1) AS months_until_full
FROM f, last;'''),
 s("aws-16","Dashboards","Now: any SQL client on the MacBook. Once studio-svc is up: Grafana, Connections, add PostgreSQL data source: host = the RDS endpoint, database jarvis, user grafana_ro, TLS verify-full with the RDS certificate bundle. studio-svc must accept Tailscale routes. Panels: shoots per month, GB per shoot, video hours, archive growth with the months-until-full number.","# on studio-svc\nsudo tailscale set --accept-routes\nnc -vz <rds-endpoint> 5432"),
 s("aws-17","Test a restore","Backups only count once you've restored one. RDS, the jarvis database, Actions, Restore to point in time, a new name like jarvis-restore-test, same VPC and sg-rds. Connect, run a starter query, compare row counts, then delete the test copy (no final snapshot). Repeat every quarter.","aws rds delete-db-instance --db-instance-identifier jarvis-restore-test --skip-final-snapshot","Deletes the test copy"),
 s("aws-18","Before month 6: move to the Paid plan","The Free plan account closes 6 months after sign-up or when the credits run out, whichever comes first. Upgrade to the Paid plan before then so the database stays; your budget alerts keep you covered. Put a reminder on your calendar for month 5."),
 s("aws-19","Quarterly security check","Rotate the jarvis_sync password (ALTER ROLE, update studio-hub's Keychain, run one sync). Patch the router (Session Manager shell, dnf update). Review IAM Access Analyzer findings, CloudTrail sign-ins, the Tailscale access rule, and Budgets.","psql \"host=$EP dbname=jarvis user=jarvis_admin sslmode=verify-full sslrootcert=$HOME/.postgresql/rds-ca.pem\" -c \"ALTER ROLE jarvis_sync PASSWORD 'new-long-one';\"")])

ORDER=["phase-0","rack-day","phase-1","office-net","hub-build","legacy-catalog","phase-2","phase-3","phase-4","legacy-clean","handoff","cloud","phase-5","phase-6","side-b","side-b-up","microshift"]
P.sort(key=lambda d:ORDER.index(d["id"]))
RULES=["No drive gets wiped until its files have a verified copy somewhere else.","Nothing faces the internet. Remote access is Tailscale only.","Three copies, two local disks, one off-site.","A backup isn't real until you've restored from it once.","Verified means SHA-256. Size matches never unlock a delete.","AI drafts, you approve. The background agent never deletes or sends anything.","Every fix ships with a test that failed first.","Keep employer data off this setup.","Label everything: drives, bays, cables.","One change at a time, and write it down."]
SETUP=("My homelab (a self-hosted operations hub for my photography business): always-on Mac mini M4 16GB/256GB (studio-hub) as the control node, in a silver 10-inch 8U rack under my standing desk "
"with a 1.5U Mac mini mount, GeeekPi 1U shelves and a 4-outlet 10-inch PDU; APC BN650M1 UPS beside the rack (USB to the Mac mini); eero 6 mesh with an eero on a shelf inside the rack; Mac mini reserved at 192.168.5.18; Wavlink DAS beside the rack; HP planned on its own shelf right under the eero; PDU at the bottom; "
"Samsung T7 4TB as the Hot tier; Sabrent DS-2BCR 2-bay USB-C dock (single mode, UHS-II SD slot used for card ingest) holding two 6TB drives as separate encrypted APFS disks (Archive, Archive-Backup), "
"the third 6TB as a monthly offline copy; those drives currently sit in a WD My Cloud EX4100 as one combined volume whose backups went to a Backblaze B2 bucket; Backblaze Computer Backup for off-site; Tailscale plus YubiKeys. "
"Software: I'm merging my Claude Code apps Dupe Patrol (SHA-256 duplicate finder), Project Archive (organizes shoots into YYYY/YYYY-MM Name folders) and tether-backup into one Swift hub with a shared core, one SQLite database and one launchd agent, "
"gated by a DATA_SAFETY.md checklist; the shareable zsh ShootSafe stays separate. Side B: an HP EliteDesk 800 G3 Mini (i3, 8GB, 500GB HDD) as studio-svc running RHEL 9 (free developer subscription) with rootless Podman, apps written as Kubernetes YAML (Uptime Kuma, ntfy, Forgejo, Prometheus, Grafana, Paperless-ngx, n8n, Stirling-PDF, restic backups to the HDD), on a 1TB DATO NVMe (2230 on a 2280 bracket) with a PNY 32GB RAM kit; later moved to MicroShift with Argo CD GitOps, with OpenShift Local on the MacBook for study (Chad uses OpenShift at work; no work data on this setup). "
"Local LLMs stay on the Mac mini via Ollama; heavy work goes to Claude. I'm a Technology Engineer comfortable with Bash, Python and PowerShell. Rules: never wipe a drive until its files have a verified copy elsewhere; nothing exposed to the internet; verified means SHA-256.")

h=open('/home/claude/runbook/index.html').read()
a=h.index('const PH=['); b=h.index('const ALL=')
new='const PH='+json.dumps(P,ensure_ascii=False)+';\nconst RULES='+json.dumps(RULES)+';\nconst SETUP='+json.dumps(SETUP)+';\n'
h=h[:a]+new+h[b:]
h=h.replace('Plan from the Homelab Build Plan doc, Nov 28, 2026.','Plan updated Dec 1, 2026.')
open('/home/claude/runbook/index.html','w').write(h)
print(len(P), sum(len(p['steps']) for p in P))
ids=[x[0] for p in P for x in p['steps']]; print(len(ids),len(set(ids)))
