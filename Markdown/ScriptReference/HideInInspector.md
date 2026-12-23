---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HideInInspector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HideInInspector.html"
source_sha256: 2185166822e43f49b81511ccead1f0a231f5e7c86351747b718935a76fa073f9
---

# HideInInspector

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Flags a variable to not appear in the Inspector.

By default, a serialized variable automatically appears in the Inspector, even if the variable is private.
A variable with this attribute can be serialized and not display in the Inspector.  
  
 Additional resources: [SerializedObject.forceChildVisibility](SerializedObject-forceChildVisibility.md), [SerializedProperty.NextVisible](SerializedProperty.NextVisible.md), [SerializedProperty.hasVisibleChildren](SerializedProperty-hasVisibleChildren.md).

```csharp
using UnityEngine;

public class HideInInspectorExample : MonoBehaviour
{
    // All these fields are serialized, but only c is visible in the inspector
    [HideInInspector]
    public int a = 5;

    [HideInInspector, SerializeField]
    private int b = 3;

    [SerializeField]
    private int c = 3;
}
```
