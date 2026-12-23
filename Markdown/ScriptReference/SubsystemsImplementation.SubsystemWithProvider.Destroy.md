---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SubsystemsImplementation.SubsystemWithProvider.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SubsystemsImplementation.SubsystemWithProvider.Destroy.html"
source_sha256: bb74d5d1e808f4ebf7361dcc787c978d1f11f3c99050c46b323842218391305f
---

# [SubsystemWithProvider](SubsystemsImplementation.SubsystemWithProvider.md).Destroy

## Declaration

```csharp
public void Destroy();
```

### Description

Destroys this instance of a subsystem.  
  
Also unloads all resources acquired during the initialization step. Call this when you no longer need this instance of a subsystem.  
  
Note: Once a subsystem is Destroyed, script can still hold a reference but calling a method on it will result in a NullArgumentException.
