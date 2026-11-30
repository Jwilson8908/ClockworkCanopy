# Clockwork Canopy Stepping Stone Six

Jordan Wilson — GAM 303

Open `ClockworkCanopy.uproject` in Unreal Engine 5.8. The startup map is `/Game/Maps/SteppingStoneSix`.

Collect three brass boiler cells in 120 seconds. One is on the main trail, one is on the upper overlook, and one is inside the workshop. Collect them in any order. Teal steam vents cost one health point per second while nearby. The robot starts with three health points.

WASD moves, the mouse looks, Space jumps, and E opens nearby workshop doors.

The win screen appears after all three objectives are collected before the deadline. The lose screen appears at the deadline with objectives unfinished, or when health reaches zero. If completion and timeout coincide exactly, timeout takes priority. Restart reloads the level and restores health, objectives, time and input. Quit exits a standalone game; in Play In Editor it stops the play session.

Gameplay Blueprints are in `Content/SteppingSix`: `BP_TimedBoilerGameMode`, `BP_BoilerCell`, `BP_SteamHazard`, `BP_BoilerHUD`, `WBP_Win` and `WBP_Lose`. Each gameplay graph has descriptive inline comment groups. The workshop doors use `Content/AnimatedInteractables/BP_Door`.

The outdoor blockout contains basic-geometry trees, rocks and bushes, cover, connected paths and ramps, an enterable workshop with doors and actual window openings, daylight and an interior skylight. The previous outdoor tutorial map remains available separately.

The optional CanopyWidgetTools editor helper creates native UMG widget trees and graph nodes during authoring. It is not used by gameplay. The game itself runs in editable Blueprints using built-in Unreal classes.

Recording instructions and narration prompts are in `Submissions/SteppingStoneSix/RecordingGuide_Wilson.txt`. This assignment requires spoken narration and repository source and commits pages. Save the submitted video as `SteppingStoneSix_Wilson.mp4`.
