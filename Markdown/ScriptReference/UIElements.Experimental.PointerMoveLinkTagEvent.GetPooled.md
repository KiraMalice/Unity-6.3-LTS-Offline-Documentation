---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.PointerMoveLinkTagEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.PointerMoveLinkTagEvent.GetPooled.html"
source_sha256: f0f6baea1f9d3429b3d3eb2ebbd072e18b332fa693ae3893ef75fc49c950be39
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PointerMoveLinkTagEvent](UIElements.Experimental.PointerMoveLinkTagEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.Experimental.PointerMoveLinkTagEvent GetPooled(UIElements.IPointerEvent evt,
string linkID,
string linkText);
```

### Returns

**PointerMoveLinkTagEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
