# Clockwork Canopy Coursework

Jordan Wilson | GAM 303 | Unreal Engine 5.8 | Private course repository

## Final Project Part I

**The final platformer submission is [Projects/Final](Projects/Final).** Open `Projects/Final/ClockworkCanopy.uproject`, press Play, then choose PLAY on the animated menu. It contains the two collectible routes, patrolling/pursuing enemies, three-hit Boiler Guardian, health/time/cell HUD, pause, victory/defeat and restart.

The completed final traceability matrix and updated test plan are in [Projects/Final/Submissions](Projects/Final/Submissions). [Final verification evidence](Projects/Final/TestEvidence/FinalVerification.json) records 174 gameplay, route and rendered-menu checks plus 94 structural checks, including their methods and limitations. All passed. Feature work is tracked in tasks #3/#4 and pull request #5. Earlier alpha and tutorial projects below are preserved as prior coursework.

## Current projects

- [Outdoor FPS level blockout](Projects/OutdoorBlockout): trees, rocks, cover, an enterable workshop with doors/windows, and two connected routes. All 28 recorded gameplay checks passed. The Word implementation plan and recording guide are in its Submissions/OutdoorBlockout folder.
- [Milestone Two platformer alpha](Projects/Alpha): the 2.5D robot platformer with double jumping, health/immunity, enemy stomping, six unique boiler cells, and the arena gate. All 78 recorded alpha checks passed. The completed matrix/test plan is in its Submissions folder; reproducible evidence is in TestEvidence.

Clone this repository using GitHub Desktop with Git LFS available, then open ClockworkCanopy.uproject inside the project folder you want. Each project keeps its own Config and Content folders. The outdoor project starts on ModuleFiveOutdoorBlockout; the alpha starts on L_ClockworkCanopy.

The alpha's boss fight and complete menus retain their later-phase schedule. The earlier button-and-door tutorial remains in the repository root; its project file opens that earlier tutorial.

## Earlier tutorial documentation

# Clockwork Canopy: Steampunk Color Puzzle

Jordan Wilson — GAM 303

Open `ClockworkCanopy.uproject` in Unreal Engine 5.8. The startup level is `/Game/Maps/ModuleFourPuzzle`. This separate tutorial project contains the new puzzle and retains the earlier tutorial assets.

## Steampunk workshop

Brass-framed valve doors, riveted copper cube fittings, mechanical pressure plates, copper overhead pipes, boilers with pressure gauges, iron supports, and a wooden workshop floor. Blue and amber remain the puzzle matching cues. Decorative geometry has no collision so it does not interfere with interaction traces or movement. All styling uses native Unreal geometry and materials.

## Play

- WASD: move; mouse: look; Space: jump.
- Aim at a nearby cube and press E or left-click to grab it. Press again to drop it.
- Place a cube on the button with the same color. The plate depresses and its linked door unlocks.
- Walk to the unlocked door, aim at it, and press E. It opens away from the player.
- Remove the matching cube. The plate rises and the door closes and locks.
- Blue and amber stations work independently. The player and wrong-color cubes cannot activate a button.

## Blueprint setup

`/Game/Interactables/BP_PhysicsPickup`: `PickupColor` is instance editable. Its Construction Script creates `ColorDMI` and sets the shared material's `Color` parameter. The existing grab/drop interaction disables collision while held and restores collision and physics when dropped.

`/Game/AnimatedInteractables/BP_Button`: assign the instance-editable `PickupColor` and `TargetDoor` in Details. Begin/end actor overlaps accept only the physics-pickup class with the matching color. `MatchingCount` handles multiple matching cubes. `UpdateState` sets the plate target and safely notifies the linked door. `AnimateButton` smoothly changes the plate's relative Z position.

`/Game/AnimatedInteractables/BP_Door`: the instance-editable `PickupColor` sets its visible color. `IsUnlocked` gates the existing overlap-and-input interaction. `SetUnlocked(false)` closes and locks the door. Opening retains the existing away-from-player direction calculation.

`/Game/Materials/M_PuzzleColor`: shared vector parameter named `Color`. Use exactly the same `PickupColor` value for a matching cube and button. The door color is a visual cue; the button's `TargetDoor` reference determines which door it controls.

All gameplay graphs contain explanatory comments. Button animation uses a 0.02-second timer with constant interpolation instead of the video's Timeline; the pressed/raised behavior is equivalent. The button moves from Z=22 to Z=16. Assign only one controlling button per door in this tutorial; multiple cubes on one button are supported, but multiple independent buttons controlling one door would need a shared gate controller.

## Recording order

1. Show a locked door before placing a cube.
2. Drop the wrong-color cube on a button. Show that the plate and door stay inactive.
3. Put the matching cube on the button. Show the plate depress, then press E at the linked door and walk through.
4. Pick up the matching cube again. Show the plate rise and the door close and lock.
5. Repeat the matching-color interaction at the other station.
6. Show the pickup Construction Script, button EventGraph, UpdateState, AnimateButton, and door Interact/SetUnlocked graphs. Zoom in and pan between logical sections so the node labels can be read.

Short narration: “Only a physics cube with the matching color activates this button. The button animates down and unlocks its assigned door, which still requires nearby input to open. Removing the cube raises the button and closes and locks the door.”

## Possible final-project use

I can adapt this puzzle to an optional workshop passage in Clockwork Canopy. Matching colors would help the player identify the cube, button, and door that belong together. The overlap checks, editable references, and lock state give me reusable interaction logic, while the main platformer movement, boiler-cell collection, and enemy-stomp systems remain the priority.

AI assistance: ChatGPT assisted with Blueprint construction, testing, and documentation. Review and understand the graphs before recording and follow the course's acknowledgment requirements.


Repository setup: The Unreal project is stored at the repository root. Git LFS tracks all .uasset and .umap files. Saved, Intermediate, DerivedDataCache, and Binaries are ignored. Earlier Module Three submission files are preserved in Submissions/ModuleThree.


## Stepping Stone Six

[Outdoor blockout with timed boiler-cell objectives and win and lose widgets](Projects/SteppingStoneSix). Includes Restart and Quit, commented gameplay Blueprints, runtime test evidence, and a narrated recording guide. Open its `ClockworkCanopy.uproject` and use the `SteppingStoneSix` map.


## Module Six animated main menu

[Open the corrected Module Six project](Projects/ModuleSixMenu). Includes Play, Controls and Rules, Credits for Jordan Wilson and Joseph Whitworth, Quit, two editable UMG animations, 10 passing menu checks, and the formatted Word implementation plan. The startup map is ModuleSixMainMenu.
