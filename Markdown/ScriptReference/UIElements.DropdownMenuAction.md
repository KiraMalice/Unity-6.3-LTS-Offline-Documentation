---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DropdownMenuAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DropdownMenuAction.html"
source_sha256: c763f14acb391435572954315b47abb2eb97aa72cbc5745872779257394fe310
---

# DropdownMenuAction

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.DropdownMenuItem](UIElements.DropdownMenuItem.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Represents a menu action item.

A [DropdownMenu](UIElements.DropdownMenu.md) contains one or more DropdownMenuAction instances.
Each DropdownMenuAction instance can have its own status and callback.
  
  
The following example shows how to create a dropdown menu with actions, sub-menu actions, and conditional actions.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;
public class DropdownMenuExample: EditorWindow
{
    public string[] playerNames = new string[] { "Alex", "Carol", "Ethan", "Jen" };

    [MenuItem("Window/UI Toolkit/DropdownMenu Example")]
    public static void ShowExample()
    {
        DropdownMenuExample wnd = GetWindow<DropdownMenuExample>();
        wnd.titleContent = new GUIContent("DropdownMenu Example");
    }

    public void CreateGUI()
    {
        var window = EditorWindow.GetWindow<EditorWindow>();
        var root = window.rootVisualElement;

        // Create a new dropdown menu
        var playersContainer = new VisualElement();
        var instructionLabel = new Label("Right Click on the player to edit their details");
        root.Add(instructionLabel);
        root.Add(playersContainer);
        
        for(int i = 0; i < playerNames.Length; i++)
        {
            var playerName = playerNames[i];
            // Set an ID for each player label
            var id = i+1;
            var playerLabel = new Label { text = playerName, name = $"label{playerName}"};
            playerLabel.AddManipulator(CreateDropdownMenu());
            playersContainer.Add(playerLabel);
        }
    }

    public IManipulator CreateDropdownMenu()
    {
       ContextualMenuManipulator menuManipulator = new ContextualMenuManipulator(
           menuEvent =>
           {
               if (menuEvent.target is not Label playerLabel)
                     return;

               // Player Name Actions
               menuEvent.menu.AppendAction("Retire Player", a =>
               {
                   playerLabel.text = $"[RETIRED] {playerLabel.text}";
                   playerLabel.style.backgroundColor = Color.gray;
                   playerLabel.style.color = Color.red;
                   playerLabel.userData = "retired";
               }, DropdownMenuAction.AlwaysEnabled, playerLabel.userData);

               menuEvent.menu.AppendAction("Set Player To Gold Status", a =>
               {
                   playerLabel.style.color = Color.yellow;
               });

               // Separate Team Actions from Player Name Actions
               menuEvent.menu.AppendSeparator();

               // Create a sub menu containing both teams
               menuEvent.menu.AppendAction("Change Team/Lizards", a =>
               {
                   playerLabel.style.backgroundColor = Color.green;
               }, ChangeTeamActionStatus, playerLabel.userData);
               menuEvent.menu.AppendAction("Change Team/Sharks", a =>
               {
                   playerLabel.style.backgroundColor = Color.cyan;
               }, ChangeTeamActionStatus, playerLabel.userData);
           });
       return menuManipulator;
    }

    public DropdownMenuAction.Status ChangeTeamActionStatus(DropdownMenuAction a)
    {
        // If a player is retired, hide the team change options
        return a.userData is string and "retired" ? DropdownMenuAction.Status.Hidden : DropdownMenuAction.Status.Normal;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [eventInfo](UIElements.DropdownMenuAction-eventInfo.md) | Provides information about the event that triggered the dropdown menu. |
| [name](UIElements.DropdownMenuAction-name.md) | The name of the item. |
| [status](UIElements.DropdownMenuAction-status.md) | The status of the item. |
| [userData](UIElements.DropdownMenuAction-userData.md) | The userData object stored by the constructor. You can use AppendAction to set it and use it in the status callbacks. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DropdownMenuAction](UIElements.DropdownMenuAction-ctor.md) | Initializes a menu action with specified parameters. |

### Public Methods

| Method | Description |
| --- | --- |
| [Execute](UIElements.DropdownMenuAction.Execute.md) | Executes the callback associated with this item. |
| [UpdateActionStatus](UIElements.DropdownMenuAction.UpdateActionStatus.md) | Updates the status flag of this item by calling the item status callback. |

### Static Methods

| Method | Description |
| --- | --- |
| [AlwaysDisabled](UIElements.DropdownMenuAction.AlwaysDisabled.md) | Creates a status callback that always returns Status.Disabled status. |
| [AlwaysEnabled](UIElements.DropdownMenuAction.AlwaysEnabled.md) | Creates a status callback that always returns Status.Normal. |

### Inherited Members
