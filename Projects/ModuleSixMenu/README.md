# Clockwork Canopy Module Six Animated Main Menu

Jordan Wilson | GAM 303 | Instructor Joseph Whitworth

Open ClockworkCanopy.uproject in Unreal Engine 5.8. The startup map is /Game/Maps/ModuleSixMainMenu. Press Play to display the animated main menu.

- Play opens the existing SteppingStoneSix gameplay level and restores mouse-look input.
- Controls shows movement controls, interactions and the boiler-cell game rules.
- Credits lists Jordan Wilson, GAM 303 and Joseph Whitworth.
- Quit ends the game session. In Play In Editor it stops Play; in a standalone game it exits the application.

The menu uses two separate editable UMG animations: MenuFadeIn for the whole menu (0.7 seconds) and InfoFadeIn for Controls and Credits (0.4 seconds). Find WBP_MainMenu and BP_MainMenuGameMode in Content/ModuleSixMenu. The widget graphs include comments explaining construction, animation playback and each button action.

Submissions/ModuleSixMenu contains the corrected recording guide and a three-sentence implementation plan. The Module Six menu tutorial requires an MP4 showing the final menu and tutorial Blueprints. It does not require the previous stepping-stone win/lose demonstration or repository pages.

The gameplay level and earlier tutorial maps remain available as supporting content. The optional CanopyWidgetTools editor plugin is only an authoring helper; gameplay and the menu use built-in Unreal classes and editable Blueprints.
