---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.PointerUpLinkTagEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.PointerUpLinkTagEvent.GetPooled.html"
source_sha256: c70e5ee024cef87d6e37a23d7bf4313fc82f5132f42ada05670e16655c672924
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PointerUpLinkTagEvent](UIElements.Experimental.PointerUpLinkTagEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.Experimental.PointerUpLinkTagEvent GetPooled(UIElements.IPointerEvent evt,
string linkID,
string linkText);
```

### Returns

**PointerUpLinkTagEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
