# Clockwork Canopy Module Three Tutorial

Jordan Wilson — GAM 303

Open ClockworkCanopy.uproject with Unreal Engine 5.8. The startup map is /Game/Maps/ModuleThreeMovement. This is a separate tutorial project; the final platformer is still in development.

## Controls

WASD: move. Mouse: look. Space: jump. E or left mouse button: interact while aiming at a nearby object. Escape: stop Play mode.

## Door demonstration

Walk to the brass door. Standing nearby without input leaves it closed. Aim at the panel and press E. The door swings away from the player. Walk through, look back at the panel, and press E to close it. Press E again from the other side to demonstrate the opposite opening direction. Interaction must pass the overlap check even if the camera trace can reach the panel.

## Turret demonstration

Continue past the door toward the turret. Its detection sphere has a 700-unit radius, marked approximately by the teal line on the center path. Move sideways within range to show the barrel tracking and firing. Leave range to show tracking and firing stop. Projectiles use collision as their root, destroy on overlap or impact, and expire after five seconds.

## Blueprints to show

- /Game/AnimatedInteractables/BP_Door: Interact, AnimateDoor, EventGraph.
- /Game/Player/BP_ClockworkPlayer: input event and TryInteract door path.
- /Game/Enemy/Turret/BP_Turret: FollowPlayer, FireAtPlayer, EventGraph.
- /Game/Enemy/Turret/BP_TurretProjectile: collision events and ProjectileMovement component.

Door animation uses a 0.02-second timer rather than a Timeline. Turret tracking uses a 0.05-second timer and firing uses a separate 0.8-second timer. Both turret functions guard against a player outside DetectionRange. No asset packs or starter content were added; geometry uses engine primitive shapes.

## Submission

Submit the MP4 screencast and the separate Module Three Skills Implementation Plan DOCX. The project is provided so you can inspect, run, and record the Blueprints. A recording of gameplay alone is insufficient: show the final Blueprint graphs at readable zoom.

AI assistance: ChatGPT assisted with Blueprint construction, test automation, and drafting the implementation plan. Review and understand the graphs and follow the course's AI acknowledgment guidance.
