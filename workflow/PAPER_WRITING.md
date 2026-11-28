# Writing a research paper

Start with the last result the reader actually saw. Write down the question that result leaves open and the comparison that could answer it. Open the relevant evidence and the author's writing guide. The names, organization, and editing permissions agreed with the author govern this manuscript.

The examples below use fictional weighing instruments. They illustrate how to write at the resolution of the evidence.

## 1. Name the object and the action

Give one name to each quantity the reader must follow. In the example, the **raw reading** comes from the instrument, the **corrected reading** comes from the model, and the **reference mass** comes from a separate measurement. Calling all three “the weight” erases the comparison. A change in noun should signal a change in object or scale, such as one load versus the mean across loads.

Replace “The system effectively personalized its estimates” with “For each load, the model subtracted the zero reading taken before that load.” The revision gives the reader an operation to reproduce. When assigning a verb, name who or what acted. The model ranked an option. An observer recorded what happened. A ranking alone supports the first verb.

## 2. Give a sentence one relationship to establish

Keep two values together when the reader needs to compare them. Give a new source of evidence, decision time, or denominator its own sentence.

Draft: “Our method improved accuracy and generalized to different instruments, although the result varied, with seven correct predictions.”

Revision: “Across eight loads on two held-out instruments, the model classified seven correctly using the current zero reading and five using the default. The current reading corrected two additional loads on instrument B. On C, one correction and one new error left the count unchanged.”

The opening sentence supplies a common denominator. The next two explain how the same overall gain could arise without a gain on every instrument. Write the mathematical definition where a reader would otherwise have to guess what was averaged or what ‘higher’ means.

## 3. Make the next sentence follow from the last

Carry a concrete noun, quantity, or open question into the next sentence. Use a transition only when the preceding evidence establishes the relationship it names.

“Both instruments had their own calibration history. A history shared by all loads on one instrument could therefore explain the advantage. We tested this explanation by exchanging zero readings between loads on the same instrument.”

The second sentence identifies an alternative the first makes plausible. That alternative determines what the third sentence holds fixed. The same technique connects fitting to use: say which coefficients training produced, then say which inputs were available when those coefficients were applied.

### A published example of a transition from observation to test

He and colleagues first report that increasing a plain network from 18 to 34 layers raises ImageNet validation error in their comparison. They then examine training curves to ask whether the deeper network also has trouble fitting the training set. Table 2 establishes the observation. Figure 4 supplies the different measurement the next question needs. The transferable writing move is to tell the reader why the next piece of evidence is necessary. A paper using another architecture would need its own evidence about optimization. [He et al., Section 4.1, Table 2 and Figure 4](https://arxiv.org/pdf/1512.03385)

## 4. Give each paragraph a reader's question

In the margin, write the question answered by the paragraph and the role of each sentence. A results paragraph often needs an observation, a distinguishing comparison, the outcome, and a bounded judgment. Start the next paragraph from the part that remains open.

When factors have equal standing, give them the same outcome, comparison unit, and grammatical form. For example, a paragraph about texture, size, and illumination can report each change against the same reference item. Then report what happened when two changes were combined. Calling the combination an interaction requires checking whether the effect of one change varies with the level of the other.

Read the end of each paragraph beside the beginning of the next. If the next question only makes sense after reading a supplemental analysis, introduce the required observation in the text or narrow the claim.

## 5. Give each section its own job

| Section | What its reader needs |
| --- | --- |
| Abstract | The question, decisive comparison, main finding, and population or material to which it applies. |
| Introduction | The closest existing capability, the specific open question, and why answering it matters. Prepare the reader for the comparison. |
| Related work | What earlier authors actually measured, what they found, and where the present question begins. Follow the agreed section hierarchy. |
| Methods | The unit of observation, source and timing of each input and reference, fitting and selection, and the comparison a reader would reproduce. |
| Results | What happened under that comparison, how often, in which units, and with what uncertainty. |
| Discussion | Which explanation the evidence supports, which alternative survives, and what further measurement would discriminate between them. |
| Figure or table | The comparison a reader can inspect directly. In its caption identify the unit, denominator, encoding, direction, and meaning of error bars when applicable. |

Trace one central quantity from the abstract through Methods to the plotted axis and conclusion. Its role can develop across sections. Its name, units, and evidential meaning should remain recognizable.

## 6. State the contribution at the level tested

Answer four questions before using a novelty claim. What could the closest previous work already do? What question remained? What did this study change or measure? Which result would have weakened the proposed advance?

For the instrument example, “the model used the current zero on these test loads” and “temperature drift caused the errors” need different experiments. The swap tests the value of matching a reading to a load. A drift explanation additionally needs an independent temperature measurement linked to that same load and its reference error. Write a replication as a replication, a model response as a model response, and an inference from prior work as a hypothesis. A negative comparison can narrow the conclusion when it discriminates between explanations.

## 7. Read backwards from the claim before handing off

1. Read the title, headings, first sentences, and captions alone. Write down the conclusion a new reader would take away.
2. Trace the strongest verb in that conclusion back to its figure, comparison, and evidence record. Recheck the reference, denominator, decision time, and exclusions.
3. Read adjacent sentences and paragraph boundaries aloud. Remove a repeated premise or supply the missing link. Preserve the author's established terminology.
4. For a scoped revision, compare against the approved source version, including protected passages. Check added text, requested change marking, section levels, numbering, cross-references, and where the reader encounters the change in the final preview. Record the version and checks in the review packet.

For a worked editorial handoff, see [the section-insertion example](../examples/manuscript-edit.md). The [research example](../examples/model-check.md) contains the observations behind the results sentences above.
