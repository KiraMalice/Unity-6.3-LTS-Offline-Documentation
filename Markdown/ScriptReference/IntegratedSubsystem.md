---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IntegratedSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IntegratedSubsystem.html"
source_sha256: 57f07b670d9c5756e519045ecca3b96f1f3015f85344b5a413a547037022c992
---

# IntegratedSubsystem

class in
UnityEngine

/

Implemented in:[UnityEngine.SubsystemsModule](UnityEngine.SubsystemsModule.md)

  

Implements interfaces:[ISubsystem](ISubsystem.md)

## Declaration

```csharp

```

### Description

An IntegratedSubsystem is initialized from an [IntegratedSubsystemDescriptor](IntegratedSubsystemDescriptor.md) for a given Subsystem (Example, Input, Environment, Display, etc.) and provides an interface to interact with that given IntegratedSubsystem until it is Destroyed. After an IntegratedSubsystem is created it can be Started or Stopped to turn on and off functionality (and preserve performance). The base type for IntegratedSubsystem only exposes this functionality; this class is designed to be a base class for derived classes that expose more functionality specific to a given IntegratedSubsystem.  
  
 Note: initializing a second IntegratedSubsystem from the same IntegratedSubsystemDescriptor will return a reference to the existing IntegratedSubsystem as only one IntegratedSubsystem is currently allowed for a single IntegratedSubsystem provider.

### Properties

| Property | Description |
| --- | --- |
| [running](IntegratedSubsystem-running.md) | Whether or not the subsystem is running. |

### Public Methods

| Method | Description |
| --- | --- |
| [Destroy](IntegratedSubsystem.Destroy.md) | Destroys this instance of a subsystem. |
| [Start](IntegratedSubsystem.Start.md) | Starts an instance of a subsystem. |
| [Stop](IntegratedSubsystem.Stop.md) | Stops an instance of a subsystem. |
