---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.ExitGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.ExitGUI.html"
source_sha256: 3deea51a18ec42e16c410e0daf908b8383bfadd6dd45d0f641a91ab621032320
---

# [GUIUtility](GUIUtility.md).ExitGUI

## Declaration

```csharp
public static void ExitGUI();
```

### Description

Puts the GUI in a state that will prevent all subsequent immediate mode GUI functions from evaluating for the remainder of the GUI loop by throwing an [ExitGUIException](ExitGUIException.md).

In Unity's immediate mode GUI system, the GUI loop procedes by calling [GUI](GUI.md) methods during a sequence of [Event](Event.md)s and these methods take action according to the [Event.type](Event-type.md). For example, when using [GUILayout](GUILayout.md), controls will first receive a [EventType.Layout](EventType.Layout.md) event to determine how much space they need, and then later receive a [EventType.Repaint](EventType.Repaint.md) event to actually draw into the space allocated for them.  
  
In this sequence, it is expected that control IDs are requested and used in the same order for each [Event](Event.md) that is processed during the GUI loop, and that the event loop does not re-enter itself. Use [GUIUtility.ExitGUI](GUIUtility.ExitGUI.md) in situations that might violate these assumptions, such as when a change in some value might change what controls are displayed next. Using this method can prevent errors such as `ArgumentException: Getting control 0's position in a group with only 0 controls when doing Repaint`.  
  
Additional resources: [GetControlID](GUIUtility.GetControlID.md).
