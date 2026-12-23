---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-jointType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-jointType.html"
source_sha256: 0fdf42613955b32f20297e767a7b44799fa3e591da70b393ede343c697044933
---

# [ArticulationBody](ArticulationBody.md).jointType

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public ArticulationJointType jointType;
```

### Description

The type of joint connecting this body to its parent body.

Changing the joint type can affect the valid range for drive limits. If existing drive limits fall outside the new joint type's valid range, they are automatically clamped and a warning is logged.
