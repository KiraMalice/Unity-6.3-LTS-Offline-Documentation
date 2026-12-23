---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.PointerDownLinkTagEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.PointerDownLinkTagEvent.GetPooled.html"
source_sha256: 5e6214f9a211978bae53ed37c99470da25a6e8fa98f98ef22700884a46037a8b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PointerDownLinkTagEvent](UIElements.Experimental.PointerDownLinkTagEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.Experimental.PointerDownLinkTagEvent GetPooled(UIElements.IPointerEvent evt,
string linkID,
string linkText);
```

### Returns

**PointerDownLinkTagEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
