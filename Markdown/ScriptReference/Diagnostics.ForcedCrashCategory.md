---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Diagnostics.ForcedCrashCategory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Diagnostics.ForcedCrashCategory.html"
source_sha256: 693c80e5da6118fe4e72056a2e823c31d906f562a5df3abb92e85253f342c158
---

# ForcedCrashCategory

enumeration

## Declaration

```csharp

```

### Description

Specifies the category of crash to cause when calling ForceCrash().

### Properties

| Property | Description |
| --- | --- |
| [AccessViolation](Diagnostics.ForcedCrashCategory.AccessViolation.md) | Cause a crash by performing an invalid memory access.The invalid memory access is performed on each platform as follows: |
| [FatalError](Diagnostics.ForcedCrashCategory.FatalError.md) | Cause a crash using Unity's native fatal error implementation. |
| [Abort](Diagnostics.ForcedCrashCategory.Abort.md) | Cause a crash by calling the abort() function. |
| [PureVirtualFunction](Diagnostics.ForcedCrashCategory.PureVirtualFunction.md) | Cause a crash by calling a pure virtual function to raise an exception. |
| [MonoAbort](Diagnostics.ForcedCrashCategory.MonoAbort.md) | Cause a crash by calling the abort() function within the Mono dynamic library. |
