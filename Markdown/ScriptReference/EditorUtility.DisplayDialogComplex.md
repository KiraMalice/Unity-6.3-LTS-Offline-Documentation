---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.DisplayDialogComplex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.DisplayDialogComplex.html"
source_sha256: f8a8807f7427e66e39d5bdc70a0a4fd7c5b83fb13cde9b77135c2344b15ef474
---

# [EditorUtility](EditorUtility.md).DisplayDialogComplex

## Declaration

```csharp
public static int DisplayDialogComplex(string title,
string message,
string ok,
string cancel,
string alt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| title | The title of the dialog box. If left null, defaults to "Unity". |
| message | Purpose for the dialog. |
| ok | Dialog function chosen. |
| cancel | Close dialog with no operation. |
| alt | Choose alternative dialog purpose. |

### Returns

**int**
Returns the ID of a button. IDs are 0, 1, or 2 and they correspond to the `ok`, `cancel` and `alt` buttons respectively. An ID of 1, which corresponds to `cancel`, returns if the dialog is closed or the user presses the Escape key.

### Description

Displays a modal dialog with three buttons.

Use it for displaying message boxes in the Editor. If `message` is null or whitespace, an `ArgumentNullException` is thrown. If `messageText` is longer than 512 characters, it is truncated and the full message is logged to the console in markdown format.  
  
`DisplayDialogComplex` is similar to [DisplayDialog](EditorUtility.DisplayDialog.md). This `DisplayDialogComplex` member
shows a dialog with three buttons. These buttons represent `ok`, `cancel` and `alt`.
`DisplayDialogComplex` returns an integer 0, 1 or 2 corresponding to the `ok`, `cancel` and `alt` buttons.  
  
The `ok` button is the default option, and can also be activated by pressing Enter.  
  
The `cancel` button is considered the "cancel" button and should usually not perform any action. On a PC, this can also be activated by pressing Escape or by clicking the dialog window close button. On a Mac, this can also be activated by pressing Escape, provided the button is called "Cancel".  
  
The `alt` button allows you to provide the user with an alternative choice in addition to the `ok` and `cancel` buttons. This button does not have a fixed keyboard shortcut.  
  
If any button's text is longer than 64 characters, an `ArgumentException` is thrown.   
  
On macOS, the orientation of the buttons may be horizontal or vertical depending on the length of the message. Additionally, if the layout is horizontal, the button layout is different from Windows or Linux, with the default button on the right and the alternate button on the far left.  
  
**Note:** `EditorUtility.DisplayDialog` and `EditorUtility.DisplayDialogComplex` are kept for backwards compatibilty. For new code, it is strongly recommended to use one of the new [EditorDialog](EditorDialog.md) methods.  
  
Additional resources:

- [EditorDialog.DisplayAlertDialog](EditorDialog.DisplayAlertDialog.md)
- [EditorDialog.DisplayAlertDialogWithOptOut](EditorDialog.DisplayAlertDialogWithOptOut.md)
- [EditorDialog.DisplayDecisionDialog](EditorDialog.DisplayDecisionDialog.md)
- [EditorDialog.DisplayDecisionDialogWithOptOut](EditorDialog.DisplayDecisionDialogWithOptOut.md)
- [EditorDialog.DisplayComplexDecisionDialog](EditorDialog.DisplayComplexDecisionDialog.md)
- [EditorDialog.DisplayComplexDecisionDialogWithOptOut](EditorDialog.DisplayComplexDecisionDialogWithOptOut.md)

![](../../StaticFiles/ScriptRefImages/EditorUtilityDisplayDialogComplex-osx.png)
  
 // UPDATE
*macOS display dialog buttons for the example below.*  
  
  
![](../../StaticFiles/ScriptRefImages/EditorUtilityDisplayDialogComplex-pc.png)  
 // UPDATE
*PC display dialog buttons for the example below.*
