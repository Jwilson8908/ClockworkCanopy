# Clockwork Canopy Outdoor Level Blockout

Jordan Wilson | GAM 303 | Unreal Engine 5.8

Open ClockworkCanopy.uproject. The startup map is /Game/Maps/ModuleFiveOutdoorBlockout. This is a separate tutorial copy; previous color-puzzle maps and assets remain available.

## Controls

WASD moves, mouse looks, Space jumps, and E opens a nearby workshop door. Both workshop doors start unlocked. No pressure plate is required in this level.

## Level flow

Start in the safe west arrival area, facing the workshop and its tall boiler chimney. Follow the brass ground strips through staggered cover around the central sightline blocker. Enter the workshop through the brass-framed front door, look through the window openings, and exit through the rear door into the teal destination court.

An alternate trail branches left before the courtyard, climbs a low ramp to an overlook, descends on the far side, and loops around the workshop to the same destination. The routes support forward and return travel. Broad clear spaces alternate with cover and the tighter workshop interior. Trees, foliage clusters, and rocks frame the yard and mark its edges.

## Modeling and scale

The reusable pieces are in /Game/OutdoorBlockout/Meshes: SM_Wall600, SM_Doorway600, and SM_Window600. Unreal Geometry Script modeling operations generated the meshes from boxes and Boolean subtraction. These are actual mesh openings, not dark surfaces painted onto solid walls. Walls are 600 cm wide, 30 cm thick, and 360 cm tall; doorway clearance is approximately 140 cm wide and 240 cm high. Window openings are 200 by 140 cm. Origins are centered at the wall base for modular placement. Static wall meshes use complex-as-simple collision to preserve the openings. Basic obstacles and ramps use the engine shapes' collision.

The first-person capsule is approximately 180 cm tall. The overlook rises 300 cm over a 1200 cm ramp run. Materials use flat placeholder colors; this is a blockout intended for testing space and traversal before art production.

## Applicable Blueprints

/Game/Player/BP_ClockworkPlayer supplies existing first-person movement and interaction tracing.
/Game/AnimatedInteractables/BP_Door supplies overlap plus input, opening away from the player, and door animation. The two placed doors have IsUnlocked enabled.
/Game/OutdoorBlockout/Blueprints/BP_BlockoutGameMode selects the player and level-specific HUD.
/Game/OutdoorBlockout/Blueprints/BP_BlockoutHUD draws only relevant controls and includes an explanatory graph comment.

The layout is static geometry; no level Blueprint is needed to position the environment. Door, window, and solid-wall assets can be selected independently in the Content Browser and inspected with the engine Modeling tools.

## Level design reference

Dan Taylor, Ten Principles of Good Level Design Part 1, Game Developer, September 29, 2013.
https://www.gamedeveloper.com/design/ten-principles-of-good-level-design-part-1-

AI assistance: ChatGPT assisted with geometry generation, Blueprint setup, testing, and documentation. Review the project and follow your course's acknowledgment requirements.
