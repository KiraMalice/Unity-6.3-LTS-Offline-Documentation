---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.KeywordRecognizer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.KeywordRecognizer.html"
source_sha256: c0434f9753427d2e4ded803feaf1d5307a4ecc6b1c683fa3b8d3e909223bc97c
---

# KeywordRecognizer

class in
UnityEngine.Windows.Speech

/

Inherits from:[Windows.Speech.PhraseRecognizer](Windows.Speech.PhraseRecognizer.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

KeywordRecognizer listens to speech input and attempts to match uttered phrases to a list of registered keywords.

There can be many keyword recognizers active at any given time, but no two keyword recognizers may be listening for the same keyword.

```csharp
using System;
using System.Text;
using UnityEngine;
using UnityEngine.Windows.Speech;

public class KeywordScript : MonoBehaviour
{
    [SerializeField]
    private string[] m_Keywords;

    private KeywordRecognizer m_Recognizer;

    void Start()
    {
        m_Recognizer = new KeywordRecognizer(m_Keywords);
        m_Recognizer.OnPhraseRecognized += OnPhraseRecognized;
        m_Recognizer.Start();
    }

    private void OnPhraseRecognized(PhraseRecognizedEventArgs args)
    {
        StringBuilder builder = new StringBuilder();
        builder.AppendFormat("{0} ({1}){2}", args.text, args.confidence, Environment.NewLine);
        builder.AppendFormat("\tTimestamp: {0}{1}", args.phraseStartTime, Environment.NewLine);
        builder.AppendFormat("\tDuration: {0} seconds{1}", args.phraseDuration.TotalSeconds, Environment.NewLine);
        Debug.Log(builder.ToString());
    }
}
```

Keyword recognizer is currently functional only on Windows 10.

### Properties

| Property | Description |
| --- | --- |
| [Keywords](Windows.Speech.KeywordRecognizer.Keywords.md) | Returns the list of keywords which was supplied when the keyword recognizer was created. |

### Constructors

| Constructor | Description |
| --- | --- |
| [KeywordRecognizer](Windows.Speech.KeywordRecognizer-ctor.md) | Create a KeywordRecognizer which listens to specified keywords with the specified minimum confidence. Phrases under the specified minimum level will be ignored. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [IsRunning](Windows.Speech.PhraseRecognizer.IsRunning.md) | Tells whether the phrase recognizer is listening for phrases. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Windows.Speech.PhraseRecognizer.Dispose.md) | Disposes the resources used by phrase recognizer. |
| [Start](Windows.Speech.PhraseRecognizer.Start.md) | Makes the phrase recognizer start listening to phrases. |
| [Stop](Windows.Speech.PhraseRecognizer.Stop.md) | Stops the phrase recognizer from listening to phrases. |

### Events

| Event | Description |
| --- | --- |
| [OnPhraseRecognized](Windows.Speech.PhraseRecognizer.OnPhraseRecognized.md) | Event that gets fired when the phrase recognizer recognizes a phrase. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PhraseRecognizedDelegate](Windows.Speech.PhraseRecognizer.PhraseRecognizedDelegate.md) | Delegate for OnPhraseRecognized event. |
