CLOCKWORK CANOPY - MILESTONE TWO ALPHA
Jordan Wilson | GAM 303 | Unreal Engine 5.8

OPEN
Unzip the complete folder, then open ClockworkCanopy.uproject in Unreal Engine 5.8. If double-click does not launch it, open Unreal Engine and use Browse to select this project. The startup map is /Game/Maps/L_ClockworkCanopy. Press Play. This is the final project's 2.5D platformer alpha, separate from the earlier first-person interaction tutorials.

CONTROLS AND GOAL
A/D or Left/Right arrows: move on the gameplay plane.
Space: jump. Release and press again in midair for the second jump.
R: reload this alpha level and retry.
Land on a maintenance bot's head while descending to stomp it and bounce. Side contact costs one of three HP; one second of immunity prevents repeated immediate damage. Falling below the level or reaching zero HP disables the robot; press R to retry.
Collect six gold boiler cells by overlapping them. There are three on the upper route and three on the lower route. No E input is needed. The count cannot increase twice for the same cell. Six progress sockets light on the arena gate; after the sixth unique cell the gate rises and allows entry.

ALPHA SCOPE
The original matrix schedules these requirements for Alpha: R01 planar movement, R02 side camera, R03 ground jump, R04 double jump, R05 health and immunity, R06 enemy stomp, R08 six unique cells, R09 authoritative totals, R10 six-cell arena gate, and R16 complete level blockout.
The Guardian model in the arena is a noncombat placeholder. Its warning/charge/recovery fight, three-hit health, victory flow, patrol/pursuit AI, full menus, gear-shaped health display, and finished effects retain their later-phase dates. The HUD confirms the gate is open after six cells. The Guardian fight is not playable in this milestone.

LEVEL FLOW
A wide safe start introduces an 80 cm jump obstacle. A stationary bot comes next, on a broad visible landing. The tree junction introduces a 220 cm ledge that needs the second jump. Two vertically separated routes each hold three cells; 200 cm gaps are inside the measured jump range. Amber lips and lamps identify landing surfaces. Background tree and pipe silhouettes are decorative and cannot block the gameplay plane. The gate approach leads to a wide arena floor with two raised side platforms.
Upper route: climb Upper A at X2700, then Upper B and C at height 400, then Upper D at height 220. The lower route runs beneath these platforms at heights zero and -160 cm. The two lowered landings provide 340 cm of headroom beneath the low upper platforms. Return steps at both ends allow backtracking. The platformer stays on Y=0.

BLUEPRINTS
/Game/Alpha/BP_ClockworkPlayer: native axis/action input events, constrained Character Movement, side camera, two jumps, 3 HP, one-second damage guard, and unique-cell registration. The single-player character owns the authoritative count and six-bit ID mask.
/Game/Alpha/BP_MaintenanceBot: separate body/head overlap boxes. A 0.02 second timer checks descending velocity and relative height before choosing stomp or body damage. Patrol and pursuit are not in the Alpha scope.
/Game/Alpha/BP_BoilerCell: editable one-hot CellMask IDs 1,2,4,8,16,32. Player overlap marks the actor consumed, registers its ID, and destroys it.
/Game/Alpha/BP_BossGate: timer reads the player count, lights sockets, and raises the blocking panel only at six cells.
/Game/Alpha/WBP_GameHUD: a simple Canvas HUD class showing controls, health, collected/remaining totals, and the alpha objective. This is not yet the later UMG menu/gear-icon implementation.
/Game/Alpha/BP_ClockworkGameMode: selects the player and HUD.
Gameplay graphs include explanatory comments. The level has no gameplay logic hidden in the Level Blueprint. All assets use original primitive arrangements and engine basic shapes/materials; no asset packs are required.

TESTING
See TestEvidence/AlphaTestResults.json and the submitted workbook's Test Plan sheet for executed checks, exact methods, and remaining scheduled tests. Test state resets are isolated runtime fixtures, never saved as played progress. An editor authoring crash was avoided by building graphs in isolated processes. Test-harness state-access and synchronous-overlap ordering issues were corrected before the final run.

REPOSITORY
Existing course repository: https://github.com/Jwilson8908/ClockworkCanopy (private). This alpha source is tracked in Projects/Alpha in the course repository. The included .gitignore excludes generated folders, and .gitattributes defines Git LFS tracking for .uasset/.umap when the project is added to a local repository.

AI assistance: ChatGPT assisted with Blueprint construction, geometry, test automation, and the test-plan update. Review the graphs and follow course acknowledgment requirements.
