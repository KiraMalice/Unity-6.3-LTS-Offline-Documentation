---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.PointerOutLinkTagEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.PointerOutLinkTagEvent.GetPooled.html"
source_sha256: 9d5a7502321800d066d061a72083b9401a6de136b446af54905a43eb560f08a4
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PointerOutLinkTagEvent](UIElements.Experimental.PointerOutLinkTagEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.Experimental.PointerOutLinkTagEvent GetPooled(UIElements.IPointerEvent evt,
string linkID);
```

### Returns

**PointerOutLinkTagEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
