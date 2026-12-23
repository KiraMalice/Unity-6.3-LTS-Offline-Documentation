---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Subsystem.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Subsystem.Destroy.html"
source_sha256: 82a4a9696d5c0a18b5d2c0d132b7e7a26d436c65cb3dcfea0b5aca3394f09776
---

**Method group is Obsolete**

# [Subsystem](Subsystem.md).Destroy

## Declaration

```csharp
Obsolete 


public void Destroy();
```

### Description

Destroys this instance of a subsystem.

Also unloads all resources acquired during initialization step. Should be called when this instance of a subsystem is no longer needed.  
  
 Note: Once a Subsystem is Destroyed, script can still hold a reference but calling a method on it will result in a NullArgumentException and output in the console.
