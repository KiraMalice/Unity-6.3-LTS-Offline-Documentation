---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IntegratedSubsystem.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IntegratedSubsystem.Destroy.html"
source_sha256: 4cf75e4cfac02881fa7cb63756dee200972b920fe1a28d075d28a22c488c7a27
---

# [IntegratedSubsystem](IntegratedSubsystem.md).Destroy

## Declaration

```csharp
public void Destroy();
```

### Description

Destroys this instance of a subsystem.

Also unloads all resources acquired during initialization step. Should be called when this instance of a subsystem is no longer needed.  
  
 Note: Once a Subsystem is Destroyed, script can still hold a reference but calling a method on it will result in a NullArgumentException.
