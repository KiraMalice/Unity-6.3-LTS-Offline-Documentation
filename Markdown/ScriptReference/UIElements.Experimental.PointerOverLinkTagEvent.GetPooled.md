---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Experimental.PointerOverLinkTagEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Experimental.PointerOverLinkTagEvent.GetPooled.html"
source_sha256: 7721833529a5e8e6723b3d0c77939956678791e79295bc927507c190721ddb94
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PointerOverLinkTagEvent](UIElements.Experimental.PointerOverLinkTagEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.Experimental.PointerOverLinkTagEvent GetPooled(UIElements.IPointerEvent evt,
string linkID,
string linkText);
```

### Returns

**PointerOverLinkTagEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
