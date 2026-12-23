---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Subsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Subsystem.html"
source_sha256: b7573e5cc9f222d874dfab98074a9f572e16af8a8d3164619b37b02ab7c4b415
---

**Method group is Obsolete**

# Subsystem

class in
UnityEngine

/

Implemented in:[UnityEngine.SubsystemsModule](UnityEngine.SubsystemsModule.md)

  

Implements interfaces:[ISubsystem](ISubsystem.md)

## Declaration

```csharp
Obsolete
```

### Description

A Subsystem is initialized from a [SubsystemDescriptorWithProvider](SubsystemsImplementation.SubsystemDescriptorWithProvider.md) for a given Subsystem (Example, Input, Display, etc.) and provides an interface to interact with that given Subsystem until it is Destroyed. After a Subsystem is created it can be Started or Stopped to turn on and off functionality (and improve performance). The base type for subsystems only exposes this functionality; this class is designed to be a base class for derived classes that expose more functionality specific to a given Subsystem.  
  
 Note: initializing a second Subsystem from the same SubsystemDescriptor will return a reference to the existing Subsystem as only one Subsystem is currently allowed for a single Subsystem provider.  
  
This subsystem base-class is deprecated. If you are creating a new subsystem type, derive from [SubsystemWithProvider](SubsystemsImplementation.SubsystemWithProvider.md) instead.
