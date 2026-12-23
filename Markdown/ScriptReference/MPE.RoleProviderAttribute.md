---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.RoleProviderAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.RoleProviderAttribute.html"
source_sha256: 809a506506d87ef66e32872703f7571d172d368066a71a6e6ec3a9f60e6c9792
---

# RoleProviderAttribute

class in
UnityEditor.MPE

## Declaration

```csharp

```

### Description

An attribute used to decorate function that defines how a slave process can interact with a main instance of Unity.

### Properties

| Property | Description |
| --- | --- |
| [eventType](MPE.RoleProviderAttribute-eventType.md) | The event that the process triggered. |
| [level](MPE.RoleProviderAttribute-level.md) | The process level (either master or slave) that the handler is registered on. |
| [name](MPE.RoleProviderAttribute-name.md) | The name of the RoleProvider. For example, StandaloneProfiler. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RoleProviderAttribute](MPE.RoleProviderAttribute-ctor.md) | Constructor for a RoleProviderAttribute. Allows you to register a handler that is triggered when a specific ProcessEvent is triggered in a UnityEditor process of a specific ProcessLevel. |
