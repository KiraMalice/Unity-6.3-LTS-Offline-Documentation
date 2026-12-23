---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ISubsystem.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ISubsystem.Destroy.html"
source_sha256: 5b714e5fa840c483a24ecbc23915c865be49d08da8dc9e92df413ce0274d978d
---

# [ISubsystem](ISubsystem.md).Destroy

## Declaration

```csharp
public void Destroy();
```

### Description

Destroys this instance of a subsystem.

Also unloads all resources acquired during initialization step. Should be called when this instance of a subsystem is no longer needed.  
  
 Note: Once a Subsystem is Destroyed, script can still hold a reference but calling a method on it will result in a NullArgumentException and output in the console.
