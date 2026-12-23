---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorDialog.DisplayDecisionDialog.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorDialog.DisplayDecisionDialog.html"
source_sha256: 08b8c7ab36a66a2bf8164fbe01ea91984aa868c4469501144d4d682500e1d5a0
---

# [EditorDialog](EditorDialog.md).DisplayDecisionDialog

## Declaration

```csharp
public static bool DisplayDecisionDialog(string titleText,
string messageText,
string yesButtonText,
string noButtonText,
DialogIconType iconType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| titleText | The title of the dialog box. If left null, defaults to "Unity". |
| messageText | The message to display in the dialog box. |
| yesButtonText | The text to display on the Yes button. If left null, it defaults to "Yes". |
| noButtonText | The text to display on the No button. If left null, it defaults to "No". |
| iconType | The icon to display in the dialog box. Defaults to [DialogIconType.Warning](DialogIconType.Warning.md). |

### Returns

**bool**
Returns `true` if the user clicked the Yes button, `false` if the user clicked the No button.

### Description

Displays a decision dialog box with a title, icon, message, and two buttons.

If `messageText` is null or whitespace, an `ArgumentNullException` is thrown.
If `messageText` is longer than 512 characters, it is truncated and the full message is logged to the console in markdown format.  
  
If any button's text is longer than 64 characters, an `ArgumentException` is thrown.  
  
The default button is the Yes button. If the user presses the enter key (return key on macOS), the Yes button is clicked.
The other button is the No button. If the user presses the escape key or closes the dialog, the No button is clicked.
On macOS, the orientation of the buttons might be horizontal or vertical depending on the length of the message.  
  
The following example demonstrates how to display a decision dialog box with a warning icon, a title, a message, and Yes and No buttons.

```csharp
using UnityEditor;
using UnityEngine;

namespace Examples
{
    public class DisplayDecisionDialogExamples : MonoBehaviour
    {
        [MenuItem("Window/EditorDialog Example/DisplayDecisionDialog with all parameters specified")]
        public static void DisplayDecisionDialogExample()
        {
            bool userResponse = EditorDialog.DisplayDecisionDialog(
                "Unity - Custom Title",
                "This is a test of the EditorDialog API. Do you wish to continue?",
                "Affirmative",
                "Negative",
                DialogIconType.Info);

            Debug.Log(userResponse);
        }

        [MenuItem("Window/EditorDialog Example/DisplayDecisionDialog with defaults")]
        public static void DisplayDecisionDialogSimpleExample()
        {
            bool userResponse = EditorDialog.DisplayDecisionDialog(null, "This is a test of the EditorDialog API with defaults. Please select an option below.", null, null);
            Debug.Log(userResponse);
        }
    }
}
```

Produces the following dialog boxes on macOS:  
![](../../StaticFiles/ScriptRefImages/DisplayDecisionDialogExample.png)  
![](../../StaticFiles/ScriptRefImages/DisplayDecisionDialogSimpleExample.png).
