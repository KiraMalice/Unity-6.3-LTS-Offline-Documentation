---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.VerticalScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.VerticalScope.html"
source_sha256: f75940c45eb283dfeed83dba8ebee6db65d757c9dd70c598ceb37c1b718cacc4
---

# VerticalScope

class in
UnityEngine

/

Implemented in:[UnityEngine.IMGUIModule](UnityEngine.IMGUIModule.md)

## Declaration

```csharp

```

### Description

Disposable helper class for managing [BeginVertical](GUILayout.BeginVertical.md) / [EndVertical](GUILayout.EndVertical.md).

All controls rendered inside this element will be placed vertically below each other. The group is automatically closed when the scope ends.  
  
![](../../StaticFiles/ScriptRefImages/GUILayoutVertical.png)  
*Vertical Layout.*

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        // Starts a vertical group
        using (var verticalScope = new VerticalScope("box"))
        {
            GUILayout.Button("I'm the top button");
            GUILayout.Button("I'm the bottom button");
        }
        // The group is now ended
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [GUILayout.VerticalScope](GUILayout.VerticalScope-ctor.md) | Create a new VerticalScope and begin the corresponding vertical group. |
