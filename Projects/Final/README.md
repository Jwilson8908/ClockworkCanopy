# Clockwork Canopy

Jordan Wilson | GAM 303 | Joseph Whitworth

Open `ClockworkCanopy.uproject` in Unreal Engine 5.8. Press Play in the editor to display the animated main menu, then choose PLAY. The gameplay map is `/Game/Maps/L_ClockworkCanopy`. The menu map is `/Game/Maps/ModuleSixMainMenu`.

## Controls and objectives

- A/D or Left/Right: move on the side-view gameplay plane.
- Space: jump. Release and press again for a second jump.
- Escape: pause in the running game. In the editor, Escape may stop Play because of Unreal's editor shortcut. Use P to pause there.
- R: restart the level.

Collect six boiler cells, three on each route, to open the arena gate. Either route can be explored first, and paths allow backtracking for missed cells. Collecting is automatic on overlap. Land on maintenance bots while descending to stomp them. Side contact costs one of three health points, followed by one second of damage immunity.

The Boiler Guardian activates after six cells and arena entry. Its cycle is a one-second red warning, a committed ground charge, then three seconds of recovery. Jump clear of the charge and descend onto the teal valve during recovery. Three successful recovery stomps restore boiler power and win. Zero health or falling below the level loses. Results display time and cells and provide Restart and Quit. There is no time limit.

## Level and implementation

The safe start teaches jumping before an enemy encounter. A raised ledge introduces double jumping. The tree junction splits into upper and lower routes. Brass platform lips and amber landing lamps identify safe surfaces. The routes reconnect before the six-cell gate and the arena's two raised platforms.

Gameplay resides in reusable Blueprint classes under `Content/Alpha` and `Content/Final`. The player owns health, unique collectible totals and the run state. The Guardian owns its combat state machine. Gameplay loops use timers. The HUD draw event only draws feedback. The Level Blueprint does not implement gameplay. The animated title widget is under `Content/ModuleSixMenu`.

The optional `CanopyWidgetTools` plugin is an editor authoring helper and is disabled. The finished assets run with built-in Unreal classes. No asset packs or Starter Content are used. Geometry and materials are original arrangements of engine primitives.

## Submission and evidence

The final traceability matrix/test plan is in `Submissions`. Executed test reports, methods, known limitations and regression scripts are in `TestEvidence`. Tests use temporary runtime fixtures; test resets do not save progress into the level. The matrix preserves the original phase schedule and distinguishes optional historical tutorial work from final-platformer requirements.

Private course repository: https://github.com/Jwilson8908/ClockworkCanopy

Final project folder: `Projects/Final`. Earlier Alpha and tutorial submissions remain separate. The instructor must have access to the private repository to grade it.

## Assistance acknowledgment

OpenAI ChatGPT/Codex assisted with Blueprint construction, geometry, test automation and submission documentation. Jordan Wilson should review the implementation and follow the course's AI acknowledgment requirements.
