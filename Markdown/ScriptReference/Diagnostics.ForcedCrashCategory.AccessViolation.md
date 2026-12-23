---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Diagnostics.ForcedCrashCategory.AccessViolation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Diagnostics.ForcedCrashCategory.AccessViolation.html"
source_sha256: 83ed244da1fd32c88398c7bf603c191354c36c81a7c9b0ef7b9fd6b0f0de9f52
---

# [ForcedCrashCategory](Diagnostics.ForcedCrashCategory.md).AccessViolation

## Declaration

```csharp

```

### Description

Cause a crash by performing an invalid memory access.  
  
The invalid memory access is performed on each platform as follows:

**OSX, Android**: Invoked using **raise(SIGSEGV)**;  
  
**Windows, Windows Store**: Invoked using **RaiseException** with EXCEPTION\_ACCESS\_VIOLATION  
  
**Other**: Invoked using **int\* p = NULL; \*p = 5;**
