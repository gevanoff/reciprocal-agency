# When unanimity cannot settle personal authority

**Reciprocal Agency contributors — research supplement, January 2027.**

The [physical-ethics falsification map](physical-ethics-falsification.md) showed why uncalibrated sums of individual welfare scores cannot uniquely determine an interpersonal ranking. Ordinal rules, including Pareto comparisons, survive that objection. But even perfect ordinal information cannot guarantee compatibility between every unanimous preference and every person's authority over a protected choice.

**Result.** The incompatibility below concerns a precise package of collective-choice rules, not consent or welfare in general. It is an exact mathematical limitation, not a finding about what experiences exist or a derivation of moral authority from physical law. The separate question of a duty to relieve suffering remains open.

## 1. The necessary claims

Sen's (1970, pp. 153–155, Theorems I–II and the example) result targets a collective-choice rule required to do all of the following:

- **Unrestricted domain:** allow every logically possible profile of individual preference orderings over the alternatives.
- **Strict unanimity (Sen's weak Pareto principle):** when every individual strictly prefers one alternative to another, the strict social preference must agree.
- **Minimal personal decisiveness:** at least two distinct people each have a fixed pair of alternatives on which their own strict preference determines the strict social preference, in either direction, regardless of the others' preferences.
- **Choice coherence:** each menu of alternatives should have at least one alternative that is socially at least as good as every other alternative in that menu.

Sen's theorem rules out the joint package; it does not require full transitivity of social preferences or independence of irrelevant alternatives. The following is an adaptation of his three-alternative example, not a new general theorem.

A private viewing of a rough cut is possible for at most one of two people before the deadline. The feasible set is fixed:

| Alternative | What happens |
| --- | --- |
| X | A alone views |
| Y | B alone views |
| Z | Neither views |

There is no joint-viewing option in this fixture. The preferences are stipulated, not inferred from welfare, physiology, or observation.

| Person | Strict ordering, best to worst |
| --- | --- |
| A | Z, X, Y |
| B | X, Y, Z |

Give A decisiveness on X versus Z and B decisiveness on Y versus Z. A rejects viewing compared to neither; B prefers their own viewing compared to neither. Thus personal decisiveness requires the strict social comparisons Z > X and Y > Z. Both A and B prefer X to Y, so strict unanimity requires X > Y. Combining those edges gives:

```text
Y > Z > X > Y
```

Every option is strictly beaten by another. No undominated alternative exists in this menu, let alone one at least as good as every other. Adding further strict comparisons cannot rescue the choice without violating a required edge.

The [executable fixture](tests/test_personal_authority.py) constructs the edges from the stated rules rather than presupposing the cycle. Across the 36 profiles comprising two strict total orders on these three alternatives, precisely two produce cycles under this particular assignment of decisive pairs. A single counterexample defeats the universal guarantee. This finite enumeration is not the general proof; consult Sen for the broader theorem, which also covers disjoint decisive pairs.

## 2. Which conclusions survive?

| Proposed resolution | What changes | Additional commitment still required |
| --- | --- | --- |
| Compare consent-admissible outcomes first | Separate causal feasibility from an authorization filter. Require unanimity only between outcomes that survive that filter. | Specify whose consent is required, when it is valid, whether dissent excludes an option and how to choose between surviving outcomes. If all physically feasible states must initially be compared under unrestricted unanimity, this no longer meets that demand. |
| Restrict preference profiles | Exclude profiles producing the conflict. For the present toy set, a sufficient restriction is that each person is indifferent among alternatives leaving their own viewing status unchanged. | Justify why preferences about others' choices should be excluded; actual third-party injuries cannot be waved away as mere meddling. A restriction sufficient here need not work on every larger menu or every assignment of rights. |
| Treat rights as powers over actions | Give A control over whether A views and B control over whether B views, rather than inserting their preferences as compulsory edges in a single global ranking. | Specify resource access, enforcement, conflicting powers, consent withdrawal, the status of inaction and exceptions. A power to permit an action does not imply a duty of another agent to provide it. |
| Preserve strict unanimity for all feasible outcomes | Drop or qualify individual decisiveness, or accept failure to select an outcome respecting all the comparisons. | Justify overriding protected choices or specify a legitimate conflict procedure. Choosing an arbitrary action does not satisfy the original joint package. |

The first and third responses can work together. For example, stipulate independently of the ordinal profile that A has refused to view, B wants and explicitly authorizes a private viewing, and neither has authority over the other's participation. Consent filtering excludes X and leaves Y and Z. A prefers Z to Y, so strict unanimity makes no selection from that residual menu. Y can be chosen if B's positive authority to take the still-available viewing opportunity defeats the alternative of withholding it. If B has only a veto over personal participation, not a claim to that opportunity, that additional selection does not follow. No number or aggregate preference has been used to infer assent.

The domain-restricted fixture is also checkable. If each individual cares only about whether they personally view, there are three preference types for each: favor viewing, oppose it, or be indifferent. All nine resulting weak-order profiles yield an undominated alternative under the specified edges. This does not establish the compatibility of all possible rights systems, or show that actual individuals have such preferences. It identifies one explicit restriction that excludes the conflict in this menu.

A useful distinction follows: a veto over an intervention on oneself is not automatically a veto over every outcome one dislikes. The adverse effects an action causes to others, if any, still need independent assessment.

## 3. Companion case: rescue with a third-party cost

As in the [rescue analysis](suffering-and-rescue.md), assume the victim has a real, severe burden and wishes for relief. This example adds a genuine external cost rather than only a preference about others' choices. It also assumes accurate information and no uncertainty about causal efficacy.

A requests rescue. B can perform a quick and otherwise low-cost intervention, and agrees to help. The sole remedy in the initial menu would consume C's own finite reserve of a scarce resource and leave C a meaningful material loss; C refuses its use. Assume no prior transfer authorization or contractual obligation, and no alternative rescue in this initial menu. Both outcomes are physically possible:

| Outcome | A (victim) | B (rescuer) | C (resource holder) |
| --- | --- | --- | --- |
| N: no intervention | severe burden continues | no expenditure | reserve retained |
| R: rescue using C's reserve | burden reliably relieved | accepted small effort | actual nonconsensual loss |

Stipulate that A and B strictly prefer R to N and C strictly prefers N to R. No strict unanimous edge favors either option. Unlike the viewing example, C's refusal concerns a resource loss, not simply dislike of what A or B does. Neither a count of preferences nor strict unanimity licenses R. If C's resource is protected by an exceptionless control power, R is authorization-inadmissible and N remains; this result reflects the stipulated authority rule, not the absence of A's suffering or an absence of reason to help.

Consider two variations:

1. C freely and validly authorizes the exact use, with any agreed compensation included. The same rescue can pass this consent gate. That consent does not erase the cost; preferences and welfare may still differ from permission.
2. B discovers a physically feasible equally effective rescue using B's own authorized reserve, at a cost B accepts. C incurs no loss. In a menu including this alternative, the conflict over C's reserve can be avoided. A prior claim that only R could help is now physically false. The existence of a permissible rescue does not by itself prove that B owes it.

A welfare concern could support a narrowly justified emergency exception to C's authority in the original menu. An exceptionless rights theory could forbid that use. A rights-as-powers theory may distinguish a resource holder's claim from an individual's control over their own body or mind. Whether costs are compensable, whether consent can be overridden, who adjudicates emergency necessity, and what counts as proportional protection remain expressly normative questions. Do not generalize this fixture to forced bodily intervention, confiscation or emergency override policy.

## 4. A narrower first-principles filter

For each contemplated collective action:

1. Determine the physical intervention menu, including inaction, consequences, affected subjects, deadlines and feasible alternatives.
2. Record evidence about welfare effects and risks, not proxy preference alone. Distinguish an actual external burden from another person's objection to an action.
3. Identify the proposed personal authority: over what act or resource, held by whom, under which conditions and any stated exceptions. Record assent or refusal independently of preference rankings.
4. Decide explicitly whether any authority constraint excludes an otherwise physically feasible intervention. Document competing claims and error-remedy procedures.
5. Apply a stated comparison rule among remaining alternatives; check for cycles and underdetermination, and identify any duty not supplied by that comparison alone.

This is a proposed analytical sequence, not a law of nature. **What is ruled out** is the unrestricted promise to preserve simultaneously all three stated social-choice conditions while guaranteeing a coherent choice under every profile. **What remains** includes several distinct consent-sensitive and welfare-sensitive rules, each requiring its own justification. The physical evidence may establish who bears a burden and which intervention works; the impossibility theorem clarifies what a collective ranking alone cannot do. Neither settles whose assent has authority or when another agent owes rescue.

The toy examples and enumeration are deterministic arithmetic and ordering checks on labels; they induce no distress or coercion and furnish no independent convergence evidence. No existing canonical claim or its status is changed.

Bibliographic source: Sen (1970), [references.bib](references.bib); [author/institutional copy](https://dash.harvard.edu/entities/publication/73120378-8203-6bd4-e053-0100007fdf3b) and [version of record](https://doi.org/10.1086/259614).
