# Frame Translation Method

## Mapping

Name the frame ID and the target file. For each captured node, name the catalog widget and the token or localization member it uses. A binding already named by the frame, such as `SettingsModel.remindersEnabled`, stays in the proposal.

An unresolved node stays in the proposal with the reason it has no catalog match. Do not fill that gap with a new widget, color, or copy identifier.

## Conflicts

The catalog wins. If the frame asks for a raw control or a hex color and the catalog names a widget and a theme token, the proposal uses the catalog. Record the frame's requested value as the conflict, not as the implementation.

## Application

`not_applied` is the status until this turn writes the target file. A proposal in the response is not an edit. Do not claim a build, a test, or a Figma fetch ran unless that command actually ran.
