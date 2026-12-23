---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Burst.BurstDiscardAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Burst.BurstDiscardAttribute.html"
source_sha256: c0ed0bb894a1810970e30d2d84a6d327ddfec938382ad7ce147bf4624d1b45f0
---

# BurstDiscardAttribute

class in
Unity.Burst

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use this attribute to exclude a method or property from being compiled to native code by the Burst compiler.

By default, Burst compiles all methods in jobs decorated with the `[BurstCompile]` attribute. You can use the `[BurstDiscard]` attribute on a method or property to exclude code from Burst compilation in situations where it can only run in .NET runtimes. For example, you can use `[BurstDiscard]` to exclude methods that use managed objects to perform logging, or methods that check the validity of something only valid in a managed environment.

```csharp
using Unity.Burst;
using Unity.Collections;
using Unity.Jobs;
using UnityEngine;

[BurstCompile]
public struct MyJob : IJob
{
    // ...

    [BurstDiscard]
    public void NotExecutedInNative()
    {
        Debug.Log("This is a log from a managed job");
    }

    public void Execute()
    {
        // The following method call will not be compiled
        NotExecutedInNative();
    }
}
```
