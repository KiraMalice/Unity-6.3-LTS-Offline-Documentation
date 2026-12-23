---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.SetDynamicFriction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.SetDynamicFriction.html"
source_sha256: b9c751daf91e9338d177868f833774bc2d50af5d32d69e1251a33350b2673c4a
---

# [ModifiableContactPair](ModifiableContactPair.md).SetDynamicFriction

## Declaration

```csharp
public void SetDynamicFriction(int i,
float dynamicFriction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |
| dynamicFriction | Dynamic friction coefficient. |

### Description

Set the value of the dynamic friction for a specified contact point in this contact pair.

Dynamic friction slows down bodies that are sliding over other bodies.  
  
Normally, it is between 0 and 1.
