---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.Configure.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.Configure.html"
source_sha256: 3bfe3fa183fe0698720d98766bcb281d184b3fd16ba5b8fe6aaf1c052ac932b5
---

# [ControlContext](Audio.ControlContext.md).Configure

## Declaration

```csharp
public void Configure(Audio.GeneratorInstance generatorInstance,
ref Audio.AudioFormat format);
```

### Description

Manually reconfigure this [GeneratorInstance](Audio.GeneratorInstance.md) with the given .

This method can only be called on nested [GeneratorInstance](Audio.GeneratorInstance.md)s (created by your code, not root processors)
and only during system-wide reconfiguration when IsSystemWideReconfiguring is true.
  
  
During system-wide reconfiguration (e.g., when the sample rate changes), the realtime audio thread is suspended,
making it safe to reconfigure nested processors. Calling this method at any other time will throw an exception.
  
  
Additional resources: [ControlContext.AllocateGenerator](Audio.ControlContext.AllocateGenerator.md), IsSystemWideReconfiguring, Exists
