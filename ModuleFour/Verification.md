# Gameplay verification

Verified after the steampunk art pass on November 14, 2026 in Unreal Engine 5.8 Play in Editor with NullRHI. These are automated runtime-state and input tests, not a rendered visual review or a recorded screencast.

- Passed: Both buttons reference their corresponding doors.
- Passed: Both doors begin locked.
- Passed: Matching pickup and button have identical configured colors.
- Passed: Wrong-color pickup differs from blue button.
- Passed: PickupMesh has a dynamic color material.
- Passed: ButtonTop has a dynamic color material.
- Passed: DoorPanel has a dynamic color material.
- Passed: Wrong-color cube does not count or unlock door.
- Passed: Wrong-color cube leaves button raised.
- Passed: E cannot open a locked door.
- Passed: Matching cube counts once and unlocks linked door.
- Passed: Matching cube depresses button.
- Passed: Unlocking does not automatically open door.
- Passed: Unrelated amber door stays locked.
- Passed: Nearby E opens unlocked blue door.
- Passed: Door hinge animates away from player.
- Passed: E grabs the matching physics cube.
- Passed: Grabbing removes matching overlap and locks door.
- Passed: Button rises after cube is picked up.
- Passed: Removing matching cube closes door.
- Passed: E drops cube and restores physics.
- Passed: Two matching cubes are tracked independently.
- Passed: Removing one matching cube keeps door unlocked.
- Passed: Removing last matching cube relocks door.
- Passed: Amber station works independently.
- Passed: Player standing on blue button does not unlock it.
- Passed: Unlinked button handles missing TargetDoor without crashing.

All 27 checks passed. Temporary extra-cube and unlinked-button fixtures were not saved into the delivered map.
