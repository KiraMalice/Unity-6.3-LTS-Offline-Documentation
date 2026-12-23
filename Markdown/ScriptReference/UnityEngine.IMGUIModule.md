---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.IMGUIModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.IMGUIModule.html"
source_sha256: 09ff2855ba33b7b94d5a9c05a9db01d66f2de983d48c2af27f50e46426ae551d
---

# UnityEngine.IMGUIModule

## Declaration

```csharp

```

### Description

The IMGUI module provides Unity's immediate mode GUI solution for creating in-game and editor user interfaces.

Additional resources: [GUI tutorial](../Manual/GUIScriptingGuide.md).

### Classes

| Class | Description |
| --- | --- |
| [Event](Event.md) | A UnityGUI event. |
| [ExitGUIException](ExitGUIException.md) | An exception that will prevent all subsequent immediate mode GUI functions from evaluating for the remainder of the GUI loop. |
| [GUI](GUI.md) | The GUI class is the interface for Unity's GUI with manual positioning. |
| [GUIContent](GUIContent.md) | The contents of a GUI element. |
| [GUILayout](GUILayout.md) | The GUILayout class is the interface for Unity gui with automatic layout. Unlike the standard GUI class which requires manual coordinates, GUILayout arranges controls based on their content and container. |
| [GUILayoutOption](GUILayoutOption.md) | Class internally used to pass layout options into GUILayout functions. You don't use these directly, but construct them with the layouting functions in the GUILayout class. |
| [GUILayoutUtility](GUILayoutUtility.md) | Utility functions for implementing and extending the GUILayout class. |
| [GUISettings](GUISettings.md) | General settings for how the GUI behaves. |
| [GUISkin](GUISkin.md) | Defines how GUI looks and behaves. |
| [GUIStyle](GUIStyle.md) | Styling information for GUI elements. |
| [GUIStyleState](GUIStyleState.md) | Specialized values for the given states used by GUIStyle objects. |
| [GUITargetAttribute](GUITargetAttribute.md) | Allows to control for which display the OnGUI is called. |
| [GUIUtility](GUIUtility.md) | Utility class for making new GUI controls. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [EventModifiers](EventModifiers.md) | Types of modifier key that can be active during an event. |
| [EventType](EventType.md) | Types of UnityGUI input and processing events. |
| [FocusType](FocusType.md) | Used by GUIUtility.GetControlID to inform the IMGUI system if a given control can get keyboard focus. This allows the IMGUI system to give focus appropriately when a user presses tab for cycling between controls. |
| [ImagePosition](ImagePosition.md) | How image and text is placed inside GUIStyle. |
| [PointerType](PointerType.md) | Pointer types. |
| [ScaleMode](ScaleMode.md) | Scaling mode to draw textures with. |
| [TextClipping](TextClipping.md) | Different methods for how the GUI system handles text being too large to fit the rectangle allocated. |
