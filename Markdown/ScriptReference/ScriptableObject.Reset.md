---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableObject.Reset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableObject.Reset.html"
source_sha256: 701087d85859d5cc1c68e91f1e271ef62599bf42198dfd48e913c201eb7d3284
---

# [ScriptableObject](ScriptableObject.md).Reset()

[Switch to Manual](../Manual/class-ScriptableObject.md "Go to ScriptableObject Component in the Manual")

## Declaration

```csharp

```

### Description

Reset to default values.

Reset is called when the user hits the Reset button in the Inspector's context menu or when adding the component the first time. This function is only called in editor mode. Reset is most commonly used to give good default values in the Inspector.

```csharp
// Sets target to a default value.
// This could be used in a follow camera.

using UnityEngine;

public class Example : ScriptableObject
{
    public GameObject target;

    void Reset()
    {
        //Output the message to the Console
        Debug.Log("Reset");
        if (!target)
            target = GameObject.FindWithTag("Player");
    }
}
```
