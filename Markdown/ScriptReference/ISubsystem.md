---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ISubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ISubsystem.html"
source_sha256: 2e53c62e69d97b2e57e1cf37ac5570275c7b66542f10cf7e2af147dd4a6085a7
---

# ISubsystem

interface in
UnityEngine

## Declaration

```csharp

```

### Description

Interface implemented by both Subsystem and [IntegratedSubsystem](IntegratedSubsystem.md) which provides control over the state of either.

### Properties

| Property | Description |
| --- | --- |
| [running](ISubsystem-running.md) | Will be true if asking the subsytem to start was successful. False in the case that the subsystem has stopped, was asked to stop or has not been started yet. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](ISubsystem.Destroy.md) | Destroys this instance of a subsystem. |
| [Start](ISubsystem.Start.md) | Starts an instance of a subsystem. |
| [Stop](ISubsystem.Stop.md) | Stops an instance of a subsystem. |
