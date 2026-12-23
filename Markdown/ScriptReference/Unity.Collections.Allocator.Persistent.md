---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.Allocator.Persistent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.Allocator.Persistent.html"
source_sha256: d5cae400b1f8507975890ab84f3153fa578ea6aac0e711120bbb51461b2267bc
---

# [Allocator](Unity.Collections.Allocator.md).Persistent

## Declaration

```csharp

```

### Description

Use a persistent allocation.

The slowest allocation but can last as long as you need it to, and if necessary, throughout the application's lifetime. It's a wrapper for a
direct call to malloc. Longer jobs can use this NativeContainer allocation type. Don't use Persistent where performance is essential.
