---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Options.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Options.html"
source_sha256: 8619fe77150ad85d79abc1ceb18c0b72aaf6acb2c4d6f425dee10370aa84a1a1
---

# Options

enumeration

## Declaration

```csharp

```

### Description

Options that define how a progress indicator behaves.

### Properties

| Property | Description |
| --- | --- |
| [None](Progress.Options.None.md) | A progress indicator that starts with no other options activated. This is the default. |
| [Sticky](Progress.Options.Sticky.md) | A sticky progress indicator displays progress information even after the task is complete. The system does not remove it automatically. You must remove it using a remove operation. |
| [Indefinite](Progress.Options.Indefinite.md) | An indefinite progress indicator shows that the associated task is in progress, but does not show how close it is to completion. |
| [Synchronous](Progress.Options.Synchronous.md) | A synchronous progress indicator updates the Editor UI as soon as it reports progress. This is the opposite of the default behavior, which is to report all progress asynchronously. |
| [Managed](Progress.Options.Managed.md) | Unity manages progress indicators. When a domain reload happens, the system cancels tasks that support cancellation, and removes their progress indicators. This is the default for progress indicators started from C#. |
| [Unmanaged](Progress.Options.Unmanaged.md) | An unmanaged progress indicator is one that Unity does not manage. Unity does not cancel unmanaged progress indicators when a domain reload happens. This is the default behavior for internal-use progress indicators started from C++ code. |
