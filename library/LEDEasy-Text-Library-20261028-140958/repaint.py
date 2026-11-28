import native_ui as n,time
n.open_project(n.ROOT/'programs'/'06-Gentle-Neon-Pulse.yme');n.click(213,14);time.sleep(.4)
# Switch tabs twice to trigger normal native painting.
n.click(281,14);time.sleep(.3);n.click(213,14);time.sleep(.8);n.screenshot('verify-06-mapping')
