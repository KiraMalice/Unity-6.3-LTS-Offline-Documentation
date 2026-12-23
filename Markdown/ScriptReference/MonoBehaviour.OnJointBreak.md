---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnJointBreak.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnJointBreak.html"
source_sha256: b7c339f37076faad96f318f51b54751ebfb09f4863be97169dc3d91a5a415f6d
---

# [MonoBehaviour](MonoBehaviour.md).OnJointBreak(float)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Description

Called when a joint attached to the same game object broke.

When a force that is higher than the breakForce of the joint, the joint will break off.
When the joint breaks off, OnJointBreak will be called and the break force applied to the joint will be passed in.
After OnJointBreak the joint will automatically be removed from the game object and deleted.  
  
Additional resources: [Joint.breakForce](Joint-breakForce.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnJointBreak(float breakForce)
    {
        Debug.Log("Joint Broke!, force: " + breakForce);
    }
}
```
