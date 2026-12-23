---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Awaitable.FixedUpdateAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Awaitable.FixedUpdateAsync.html"
source_sha256: ced5921f0c241aa94cf84cdcc44dd049041dc08843a4549284e095097c095007
---

# [Awaitable](Awaitable.md).FixedUpdateAsync

## Declaration

```csharp
public static Awaitable FixedUpdateAsync(CancellationToken cancellationToken);
```

### Description

Resumes execution on the next fixed update frame.

**Note:** This method can only be called from the main thread and always completes on main thread.
Also, in the Editor, this Awaitable will only complete when the game is playing (it will never complete otherwise).
