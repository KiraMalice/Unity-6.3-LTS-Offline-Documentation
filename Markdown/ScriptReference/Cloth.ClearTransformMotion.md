---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth.ClearTransformMotion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth.ClearTransformMotion.html"
source_sha256: 4501027810a72585fe8b23a76170f45bd2a510a89b65b913202090c85e0ccc22
---

# [Cloth](Cloth.md).ClearTransformMotion

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public void ClearTransformMotion();
```

### Description

Clear the pending transform changes from affecting the cloth simulation.

When the transform of a cloth changes, the cloth will not directly follow that change, but instead, the new positions of the SkinnedMeshRenderer's vertices will affect the cloth through the configured constraints in the next cloth simulation update, so that moving the tranform will result in realistic motion of the cloth.  
  
You can call ClearTransformMotion on the cloth to change this behavior. Calling ClearTransformMotion will move the cloth simulation particles along with the transform, so that the transform movement has no effect on the cloth simulation. This is useful if you want to teleport Characters from one point in the Scene to another, without having the cloth suddenly jerk into place.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    Vector3 newPosition;

    void Start()
    {
        transform.position = newPosition;
        GetComponent<Cloth>().ClearTransformMotion();
    }
}
```
