---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebGLExceptionSupport.ExplicitlyThrownExceptionsOnly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebGLExceptionSupport.ExplicitlyThrownExceptionsOnly.html"
source_sha256: 42188d80576c1a748c6127b5c8466c04b7d2b336a8ea6bb8e95d56687c460016
---

# [WebGLExceptionSupport](WebGLExceptionSupport.md).ExplicitlyThrownExceptionsOnly

## Declaration

```csharp

```

### Description

Enable throw support.

With this option, exceptions can be thrown and caught in WebGL. But only exceptions explictly thrown will work. NullReferenceExceptions can still cause your content to fail. This has a significant cost in performance and build size over [WebGLExceptionSupport.None](WebGLExceptionSupport.None.md), so only use it when you need it.
