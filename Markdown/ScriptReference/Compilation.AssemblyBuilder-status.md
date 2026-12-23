---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Compilation.AssemblyBuilder-status.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Compilation.AssemblyBuilder-status.html"
source_sha256: 3f9ccee863baec7daf446ad4450303970c8c58715cd32a18e2057174d266885a
---

**Method group is Obsolete**

# [AssemblyBuilder](Compilation.AssemblyBuilder.md).status

## Declaration

```csharp
Obsolete 

public Compilation.AssemblyBuilderStatus status;
```

### Description

Current status of assembly build. (Read Only)

Returns [AssemblyBuilderStatus.NotStarted](Compilation.AssemblyBuilderStatus.NotStarted.md) before AssemblyBuilder.Build has been called.   
Returns [AssemblyBuilderStatus.IsCompiling](Compilation.AssemblyBuilderStatus.IsCompiling.md) during build and [AssemblyBuilderStatus.Finished](Compilation.AssemblyBuilderStatus.Finished.md) once the build finishes.  
  
Accessing this property in a loop on the main thread until it returns [AssemblyBuilderStatus.Finished](Compilation.AssemblyBuilderStatus.Finished.md) is allowed. This will block the main thread until the build finishes.  
  
Additional resources: AssemblyBuilder.Build.
