---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.RoleProviderAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.RoleProviderAttribute-ctor.html"
source_sha256: 55a072d398a0b45abb9b5dbfd933a0c9937755237f2efc3e7216b164ea01e30a
---

# RoleProviderAttribute Constructor

## Declaration

```csharp
public RoleProviderAttribute(string name,
MPE.ProcessEvent eventType);
```

## Declaration

```csharp
public RoleProviderAttribute(MPE.ProcessLevel level,
MPE.ProcessEvent eventType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the RoleProvider. For example, StandaloneProfiler. |
| eventType | The event that the process triggered. |
| level | The process level (either master or slave) that this handler should be registered on. |

### Description

Constructor for a RoleProviderAttribute. Allows you to register a handler that is triggered when a specific [ProcessEvent](MPE.ProcessEvent.md) is triggered in a UnityEditor process of a specific [ProcessLevel](MPE.ProcessLevel.md).
