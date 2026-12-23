---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildOptions.EnableHeadlessMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildOptions.EnableHeadlessMode.html"
source_sha256: 542edc4e7ccb6f22f960626649840c42756fd6fe799a7aa081ad8be6b2b2a87e
---

**Method group is Obsolete**

# [BuildOptions](BuildOptions.md).EnableHeadlessMode

## Declaration

```csharp
Obsolete
```

### Description

Options for building the standalone player in headless mode.

The application output compiles the standalone player based on the following target platforms:  
  
**Mac player:** Compiled as a standard console application.  
  
**Win Player:** Compiled with /System:Console and runs as a standard windows console application.  
  
**Linux player:** Compiled as a standard console application.  
  
UNITY\_SERVER will be defined when building managed assemblies.
