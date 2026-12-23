---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.KeyboardNavigationOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.KeyboardNavigationOperation.html"
source_sha256: 9ede7599383cf9423c88e2a5eab9a54a01e81b5d8d988b8dec20ebaa7876a975
---

# KeyboardNavigationOperation

enumeration

## Declaration

```csharp

```

### Description

Represents an operation that the user is trying to accomplish through a specific input mechanism.

Tests the received callback value for [KeyboardNavigationManipulator](UIElements.KeyboardNavigationManipulator.md) against the values of this enum to implement the operation in your UI.

### Properties

| Property | Description |
| --- | --- |
| [None](UIElements.KeyboardNavigationOperation.None.md) | Default value. Indicates an uninitialized enum value. |
| [SelectAll](UIElements.KeyboardNavigationOperation.SelectAll.md) | Selects all UI selectable elements or text. |
| [Cancel](UIElements.KeyboardNavigationOperation.Cancel.md) | Cancels the current UI interaction. |
| [Submit](UIElements.KeyboardNavigationOperation.Submit.md) | Submits or concludes the current UI interaction. |
| [Previous](UIElements.KeyboardNavigationOperation.Previous.md) | Moves up to the previous item. |
| [Next](UIElements.KeyboardNavigationOperation.Next.md) | Moves down to the next item. |
| [MoveRight](UIElements.KeyboardNavigationOperation.MoveRight.md) | Moves to the right. |
| [MoveLeft](UIElements.KeyboardNavigationOperation.MoveLeft.md) | Moves to the left. |
| [PageUp](UIElements.KeyboardNavigationOperation.PageUp.md) | Moves the selection up one page (in a list that has a scrollable area). |
| [PageDown](UIElements.KeyboardNavigationOperation.PageDown.md) | Moves the selection down one page (in a list that has a scrollable area). |
| [Begin](UIElements.KeyboardNavigationOperation.Begin.md) | Selects the first element. |
| [End](UIElements.KeyboardNavigationOperation.End.md) | Selects the last element. |
