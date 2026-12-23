---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.HorizontalScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.HorizontalScope.html"
source_sha256: 4f876130986375c3eb31a1a9eb317be999d51b259645c5bfade261f59d3e5400
---

# HorizontalScope

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

Disposable helper class for managing [BeginHorizontal](GUILayout.BeginHorizontal.md) / [EndHorizontal](GUILayout.EndHorizontal.md).

All controls rendered inside this element will be placed horizontally next to each other. The `using` statement means [BeginHorizontal](GUILayout.BeginHorizontal.md) and [EndHorizontal](GUILayout.EndHorizontal.md) are not needed.  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutHorizontal.png)  
*Horizontal Layout.*

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        // Starts a horizontal group
        using (var horizontalScope = new GUILayout.HorizontalScope("box"))
        {
            GUILayout.Button("I'm the first button");
            GUILayout.Button("I'm to the right");
        }
        // Now the group is ended.
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [GUILayout.HorizontalScope](GUILayout.HorizontalScope-ctor.md) | Create a new HorizontalScope and begin the corresponding horizontal group. |
