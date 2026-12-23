---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.SubsystemsModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.SubsystemsModule.html"
source_sha256: 438248d5bdfb26b182ad28ce593135fdf35044528ad718ac1fe1eef2de30987b
---

# UnityEngine.SubsystemsModule

## Declaration

```csharp

```

### Description

The Subsystem module contains the definitions and runtime support for general subsystems in Unity.

### Classes

| Class | Description |
| --- | --- |
| [IntegratedSubsystem](IntegratedSubsystem.md) | An IntegratedSubsystem is initialized from an IntegratedSubsystemDescriptor for a given Subsystem (Example, Input, Environment, Display, etc.) and provides an interface to interact with that given IntegratedSubsystem until it is Destroyed. After an IntegratedSubsystem is created it can be Started or Stopped to turn on and off functionality (and preserve performance). The base type for IntegratedSubsystem only exposes this functionality; this class is designed to be a base class for derived classes that expose more functionality specific to a given IntegratedSubsystem. Note: initializing a second IntegratedSubsystem from the same IntegratedSubsystemDescriptor will return a reference to the existing IntegratedSubsystem as only one IntegratedSubsystem is currently allowed for a single IntegratedSubsystem provider. |
| [IntegratedSubsystemDescriptor](IntegratedSubsystemDescriptor.md) | Information about a subsystem that can be queried before creating a subsystem instance. |
| [SubsystemDescriptorStore](SubsystemsImplementation.SubsystemDescriptorStore.md) | Registration entry point for subsystems to register their descriptor. |
| [SubsystemDescriptorWithProvider](SubsystemsImplementation.SubsystemDescriptorWithProvider.md) | Information about a SubsystemWithProvider that can be queried before creating a subsystem instance. |
| [SubsystemManager](SubsystemManager.md) | Gives access to subsystems which provide additional functionality through plugins. |
| [SubsystemProvider](SubsystemsImplementation.SubsystemProvider.md) | A provider that supplies data to a subsystem, generally for platform-specific implementations. |
| [SubsystemWithProvider](SubsystemsImplementation.SubsystemWithProvider.md) | A subsystem is initialized from a SubsystemDescriptorWithProvider for a given subsystem (Session, Plane, Face, etc.) and provides an interface to interact with that given subsystem until it is Destroyed. After a subsystem is created, it can be Started or Stopped to turn on and off functionality and preserve performance. The base type for the subsystem only exposes this functionality; this class is designed to be a base class for derived classes that expose more functionality specific to a given subsystem.\*Note:\* Initializing a second subsystem from the same subsystem descriptor will return a reference to the existing subsystem, because only one subsystem is currently allowed for a single subsystem provider. |
