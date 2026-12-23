---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ExecuteInEditMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ExecuteInEditMode.html"
source_sha256: abbec5cc731309c22ed72f4d01e5221a618847d9dc72926e90d04ec562312993
---

# ExecuteInEditMode

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Causes a MonoBehaviour-derived class to execute in Edit mode in addition to at runtime.

By default, MonoBehaviour [event functions](../Manual/event-functions.md) only execute at runtime. Applying `ExecuteInEditMode` to a MonoBehaviour-derived class causes the event functions for any instance of that class to also execute in Edit mode.  
  
This attribute targets classes, but it only has an effect on classes that inherit from [MonoBehaviour](MonoBehaviour.md).  
  
This attribute is not recommended because it is not compatible with editing in prefab editing mode. The recommended alternative is [ExecuteAlways](ExecuteAlways.md).  
  
If you're editing a prefab containing a MonoBehaviour with the `ExecuteInEditMode` attribute in prefab editing mode and you then enter Play mode, Unity exits prefab editing mode to prevent accidental modification to the prefab caused by logic intended for Play mode only.  
  
To keep prefab editing mode open while in Play mode, use the [ExecuteAlways](ExecuteAlways.md) attribute instead. If you do this, you must take care to ensure your runtime MonoBehaviour code does not modify the prefab you're editing in ways intended to occur only during gameplay. For more details, refer to [ExecuteAlways](ExecuteAlways.md).  
  
In Edit mode, event functions are not called as frequently or under all the same conditions as they are at runtime. Event functions are called under the following conditions:

- [Awake](MonoBehaviour.Awake.md) is called only when a new instance of the script component is created. This happens when Unity loads a scene that contains the component or when you create a new component in the Editor, for example through the **Component** menu.
- [Update](MonoBehaviour.Update.md) is called on every redraw of the **Scene** view or **Game** view. This happens when something in the scene changes, for example, the position of a GameObject or when you navigate the scene with the mouse or keys.
- [OnGUI](MonoBehaviour.OnGUI.md) is called when the **Game** view receives a non-Editor-only [Event](Event.md) that it doesn't use and doesn't forward to the Editor's keyboard shortcut system. For example, `OnGUI` is called on receiving an instance of [EventType.ScrollWheel](EventType.ScrollWheel.md) that's not forwarded to [EventType.KeyDown](EventType.KeyDown.md) or [EventType.KeyUp](EventType.KeyUp.md). Events forwarded to the **Game** view are added to a queue and aren't guaranteed to be processed immediately.
- [OnRenderObject](MonoBehaviour.OnRenderObject.md) and other rendering callback functions are called on every redraw of the **Scene** view or **Game** view.

See Also: [ExecuteAlways](ExecuteAlways.md), [Application.IsPlaying](Application.IsPlaying.md), [runInEditMode](MonoBehaviour-runInEditMode.md), [EditorApplication.QueuePlayerLoopUpdate](EditorApplication.QueuePlayerLoopUpdate.md).

```csharp
// The PrintAwake script is placed on a GameObject. Usually, the Awake function is
// called when the GameObject with this script is initialized at runtime. Due to the ExecuteInEditMode
// attribute, the Editor also calls Awake when the script component is created via an Editor menu or when a scene that contains it is loaded.
// The Update function is called when the Scene view needs to render, which happens when something in the scene changes or you navigate the scene with mouse or keyboard inputs.

using UnityEngine;

[ExecuteInEditMode]
public class PrintAwake : MonoBehaviour
{
    void Awake()
    {
        Debug.Log("Editor causes this Awake");
    }

    void Update()
    {
        Debug.Log("Editor causes this Update");
    }
}
```
