---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.AreaScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.AreaScope.html"
source_sha256: 7d7bac8ec92b2f9634acb6c57b0856ef15a15832b83c2a747001c101b71ab837
---

# AreaScope

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

Disposable helper class for managing [BeginArea](GUILayout.BeginArea.md) / [EndArea](GUILayout.EndArea.md).

[BeginArea](GUILayout.BeginArea.md) is called at construction, and [EndArea](GUILayout.EndArea.md) is called when the instance is disposed.
By default, any GUI controls made using GUILayout are placed in the top-left corner of the screen.
If you want to place a series of automatically laid out controls in an arbitrary area, use [GUILayout.BeginArea](GUILayout.BeginArea.md) to define a new area for the automatic layouting system to use.  
  
Additional resources: [BeginArea](GUILayout.BeginArea.md), [EndArea](GUILayout.EndArea.md)  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutArea.png)  
*Explained Area of the example.*

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        using (var areaScope = new GUILayout.AreaScope(new Rect(10, 10, 100, 100)))
        {
            GUILayout.Button("Click me");
            GUILayout.Button("Or me");
        }
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [GUILayout.AreaScope](GUILayout.AreaScope-ctor.md) | Create a new AreaScope and begin the corresponding Area. |
