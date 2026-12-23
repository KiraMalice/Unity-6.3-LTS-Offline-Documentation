---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Il2CppStacktraceInformation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Il2CppStacktraceInformation.html"
source_sha256: 055b5429c984235922f34648ebc8d96d704beb401796aef3aa34fd07a28b07b2
---

# Il2CppStacktraceInformation

enumeration

## Declaration

```csharp

```

### Description

Stack trace information options to choose how much information to include in IL2CPP generated stack traces.

### Properties

| Property | Description |
| --- | --- |
| [MethodOnly](Il2CppStacktraceInformation.MethodOnly.md) | MethodOnly will only provide the method name in managed stack traces. |
| [MethodFileLineNumber](Il2CppStacktraceInformation.MethodFileLineNumber.md) | MethodFileLineNumber will provide the method name, the file, and the line number in the file for each frame in a managed stack trace. This matches Mono's stack trace behavior. This may increase the size of the project by a few megabytes depending on the amount of scripts in the project. |
