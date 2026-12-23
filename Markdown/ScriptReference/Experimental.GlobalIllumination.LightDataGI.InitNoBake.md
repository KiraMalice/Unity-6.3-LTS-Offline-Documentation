---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.LightDataGI.InitNoBake.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.LightDataGI.InitNoBake.html"
source_sha256: d19589ad2d82d8ccd48ab0b05ad4d6d1c91efb1527069aff7a6bca3900c2c443
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [LightDataGI](Experimental.GlobalIllumination.LightDataGI.md).InitNoBake

## Declaration

```csharp
public void InitNoBake(EntityId lightEntityId);
```

## Declaration

```csharp
Obsolete 


public void InitNoBake(int lightInstanceID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lightEntityId | EntityId of the light. |
| lightInstanceID | InstanceID of the light. (Use EntityId instead). |

### Description

Initialize a light so that the baking backends ignore it.
