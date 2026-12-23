---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint.OnJointBreak.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint.OnJointBreak.html"
source_sha256: fbae65aed01e4d659fdd63580ba1a5f7dddad373fa6f2064a91f14068f807287
---

# [Joint](Joint.md).OnJointBreak(float)

## Declaration

```csharp

```

### Description

Called when a joint attached to the same game object broke.

When a force that is higher than the breakForce of the joint, the joint will break off.
When the joint breaks off, OnJointBreak will be called and the break force applied to the joint will be passed in.
After OnJointBreak the joint will automatically be removed from the game object and deleted.  
  
Note: OnJointBreak is called by Unity, it is not a function you can call from a joint.  
  
Additional resources: [Joint.breakForce](Joint-breakForce.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnJointBreak(float breakForce)
    {
        Debug.Log("A joint has just been broken!, force: " + breakForce);
    }
}
```
