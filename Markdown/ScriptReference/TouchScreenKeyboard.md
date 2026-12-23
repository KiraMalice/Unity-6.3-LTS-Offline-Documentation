---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard.html"
source_sha256: ae5b9f9da36aebdce6353950ec7c487b9e0bca36d30e46e5f622667e8de9e705
---

# TouchScreenKeyboard

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Interface for on-screen keyboards. Only native iPhone, Android, and Windows Store Apps are supported.

This interface allows to display different types of the keyboard: ASCII,
Numbers, URL, Email, and others.  
  
Because the appearance of the keyboard has the potential to obscure
portions of your user interface, it is up to you to make sure that parts
of your user interface are not obscured when the keyboard is being
displayed.  
  
`TouchScreenKeyboard.visible` and `TouchScreenKeyboard.area` should be
used to determine if the keyboard is being shown (activated) and what
portion of the screen is using.  
  
**Universal Windows Platform**: On Universal Windows Apps the touch screen keyboard is supported when physical keyboard is not connected.  
  
**Note**: Attempting to access any properties of this class on an unsupported platform throws an exception. If you're targeting multiple platforms, make sure your code checks [TouchScreenKeyboard.isSupported](TouchScreenKeyboard-isSupported.md) before attempting to use it.

### Static Properties

| Property | Description |
| --- | --- |
| [area](TouchScreenKeyboard-area.md) | Indicates the portion of the screen that is currently covered by the on-screen keyboard. |
| [hideInput](TouchScreenKeyboard-hideInput.md) | Will text input field above the keyboard be hidden when the keyboard is on screen? |
| [inputFieldAppearance](TouchScreenKeyboard-inputFieldAppearance.md) | Returns the current visibility status of the on-screen keyboard's input field. (Read Only) |
| [isInPlaceEditingAllowed](TouchScreenKeyboard-isInPlaceEditingAllowed.md) | Checks if the text within an input field can be selected and modified while TouchScreenKeyboard is open. |
| [isSupported](TouchScreenKeyboard-isSupported.md) | Checks if on-screen keyboards are supported. |
| [visible](TouchScreenKeyboard-visible.md) | Returns true whenever any keyboard is visible on the screen. |

### Properties

| Property | Description |
| --- | --- |
| [active](TouchScreenKeyboard-active.md) | Is the keyboard visible or sliding into the position on the screen? |
| [canGetSelection](TouchScreenKeyboard-canGetSelection.md) | Specifies whether the TouchScreenKeyboard supports the selection property. (Read Only) |
| [canSetSelection](TouchScreenKeyboard-canSetSelection.md) | Specifies whether the TouchScreenKeyboard supports the selection property. (Read Only) |
| [characterLimit](TouchScreenKeyboard-characterLimit.md) | How many characters the keyboard input field is limited to. 0 = infinite. |
| [selection](TouchScreenKeyboard-selection.md) | Gets or sets the character range of the selected text within the string currently being edited. |
| [status](TouchScreenKeyboard-status.md) | Returns the status of the on-screen keyboard. (Read Only) |
| [targetDisplay](TouchScreenKeyboard-targetDisplay.md) | Specifies on which display the on-screen keyboard will appear. |
| [text](TouchScreenKeyboard-text.md) | Returns the text displayed by the input field of the keyboard. |
| [type](TouchScreenKeyboard-type.md) | Returns the TouchScreenKeyboardType of the keyboard. |

### Static Methods

| Method | Description |
| --- | --- |
| [Open](TouchScreenKeyboard.Open.md) | Opens the native keyboard provided by OS on the screen. |
