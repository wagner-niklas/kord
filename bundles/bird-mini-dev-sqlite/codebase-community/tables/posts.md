---
type: table
title: posts
description: SQLite table posts with 21 columns.
'@context':
- ../context.jsonld
- '@base': https://w3id.org/kord/bundle/bird-mini-dev-sqlite/codebase-community/
'@id': tables/posts
'@type': Table
isPartOf: ./
page: tables/posts.md
generated: {'@id': activities/build-bird-mini-dev-2026-11-23b, by: kord-builder/0562d4a4a09a, at: '2026-11-23T14:35:11Z'}
resource: sqlite://codebase-community/posts
tableSchema:
  '@type': Schema
  hasColumn:
  - '@id': tables/posts#col-id
    '@type': Column
    name: Id
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 1
    required: true
    declaredNotNull: true
    datatype: xsd:integer
    label: posts.Id
    evidence: [references/database-schema#posts]
    primaryKeyPosition: 1
    semanticRole: identifier
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 91966
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 115378
    claim:
    - '@id': tables/posts#col-id-description
      '@type': Claim
      statement: the post id
      about: tables/posts#col-id
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-id]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-posttypeid
    '@type': Column
    name: PostTypeId
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 2
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.PostTypeId
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 7
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 7
      frequentValue:
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 47755}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 42912}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 640}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 639}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 5}
      frequentValuesComplete: true
    claim:
    - '@id': tables/posts#col-posttypeid-description
      '@type': Claim
      statement: the id of the post type
      about: tables/posts#col-posttypeid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-posttypeid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-acceptedanswerid
    '@type': Column
    name: AcceptedAnswerId
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 3
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.AcceptedAnswerId
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 77269
      distinctCount: 14697
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 5
      maxValue: 115345
    claim:
    - '@id': tables/posts#col-acceptedanswerid-description
      '@type': Claim
      statement: the accepted answer id of the post
      about: tables/posts#col-acceptedanswerid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-acceptedanswerid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-creaiondate
    '@type': Column
    name: CreaionDate
    belongsToTable: tables/posts
    sqlType: DATETIME
    position: 4
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.CreaionDate
    evidence: [references/database-schema#posts]
    semanticRole: time
    altLabel: Creation Date
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 91255
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2009-02-02 14:21:12.0'
      maxValue: '2014-09-14 02:09:23.0'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/posts#col-creaiondate-description
      '@type': Claim
      statement: the creation date of the post
      about: tables/posts#col-creaiondate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-creaiondate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-score
    '@type': Column
    name: Score
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 5
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.Score
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 130
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: -19
      maxValue: 192
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 23215}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 20194}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 15477}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 10067}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 6320}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 4208}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 2893}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1975}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1331}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 973}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-score-description
      '@type': Claim
      statement: the score of the post
      about: tables/posts#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-score]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-score-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Score is a per-post numeric score that can be summed across posts to get a total score.'
      about: tables/posts#col-score
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-viewcount
    '@type': Column
    name: ViewCount
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 6
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.ViewCount
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 49054
      distinctCount: 3714
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 175495
    claim:
    - '@id': tables/posts#col-viewcount-description
      '@type': Claim
      statement: the view count of the post
      about: tables/posts#col-viewcount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-viewcount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-viewcount-scale
      '@type': Claim
      statement: 'Scale: Higher view count means the post has higher popularity'
      about: tables/posts#col-viewcount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-viewcount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: Higher view count means the post has higher popularity
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-viewcount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. ViewCount is a count of views per post, so summing over posts gives the total number of views.'
      about: tables/posts#col-viewcount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-body
    '@type': Column
    name: Body
    belongsToTable: tables/posts
    sqlType: TEXT
    position: 7
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.Body
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 220
      distinctCount: 91732
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: "\n\n<p>If I have understood correctly, then the problem is to find a probability distribution for the time at which the first run of $n$ or more heads ends.</p>\n\n<p><em>Edit</em> The probabilities can be determined accurately and quickly using matrix multiplication, and it is also possible to analytically compute the mean as $\\\\mu_-=2^{n+1}-1$ and the variance as $\\\\sigma^2=2^{n+2}\\\\left(\\\\mu-n-3\\\\right) -\\\\mu^2 + 5\\\\mu$ where $\\\\mu=\\\\mu_-+1$, but there is probably not a simple closed form for the distribution itself. Above a certain number of coin flips the distribution is essentially a geometric distribution: it would make sense to use this form for larger $t$. </p>\n\n<p>The evolution in time of the probability distribution in state space can be modelled using a transition matrix for $k=n+2$ states, where $n=$ the number of consecutive coin flips. The states are as follows:</p>\n\n<ul>\n<li>State $H_0$, no heads</li>\n<li>State $H_i$, $i$ heads, $1\\\\le i\\\\le(n-1)$</li>\n<li>State $H_n$, $n$ or more heads</li>\n<li>State $H_*$, $n$ or more heads followed by a tail</li>\n</ul>\n\n<p>Once you get into state $H_*$ you can't get back to any of the other states.</p>\n\n<p>The state transition probabilities to get into the states are as follows</p>\n\n<ul>\n<li>State $H_0$: probability $\\\\frac12$ from $H_i$, $i=0,\\\\ldots,n-1$, i.e. including itself but not state $H_n$</li>\n<li>State $H_i$: probability $\\\\frac12$ from $H_{i-1}$</li>\n<li>State $H_n$: probability $\\\\frac12$ from $H_{n-1},H_n$, i.e. from the state with $n-1$ heads and itself</li>\n<li>State $H_*$: probability $\\\\frac12$ from $H_n$ and probability 1 from $H_*$ (itself)</li>\n</ul>\n\n<p>So for example, for $n=4$, this gives the transition matrix</p>\n\n<p>$$ X = \\\\left\\\\{\n\\\\begin{array}{c|cccccc}\n&amp; H_0 &amp; H_1 &amp; H_2 &amp; H_3 &amp; H_4 &amp; H_*  \\\\\\\\\n\\\\hline\nH_0 &amp; \\\\frac12 &amp; \\\\frac12&amp; \\\\frac12&amp; \\\\frac12 &amp;0 &amp; 0 \\\\\\\\ \nH_1 &amp;  \\\\frac12 &amp;0 &amp; 0 &amp;0 &amp; 0 &amp; 0 \\\\\\\\\nH_2 &amp; 0 &amp; \\\\frac12 &amp;0 &amp;0 &amp; 0 &amp; 0 \\\\\\\\\nH_3 &amp; 0 &amp; 0 &amp;\\\\frac12 &amp;0 &amp; 0 &amp; 0 \\\\\\\\\nH_4 &amp; 0 &amp; 0 &amp;0 &amp;\\\\frac12 &amp; \\\\frac12 &amp; 0 \\\\\\\\\nH_* &amp; 0 &amp; 0 &amp; 0&amp;0 &amp;\\\\frac12 &amp; 1\n\\\\end{array}\\\\right\\\\}\n$$</p>\n\n<p>For the case $n=4$, the initial vector of probabilities $\\\\mathbf{p}$ is $\\\\mathbf{p}=(1,0,0,0,0,0)$. In general the initial vector has\n$$\\\\mathbf{p}_i=\\\\begin{cases}1&amp;i=0\\\\\\\\0&amp;i&gt;0\\\\end{cases}$$</p>\n\n<p>The vector $\\\\mathbf{p}$ is the probability distribution in <em>space</em> for any given time. The required cdf is a cdf in <em>time</em>, and is the probability of having seen at least $n$ coin flips end by time $t$. It can be written as $(X^{t+1}\\\\mathbf{p})_k$, noting that we reach state $H_*$ 1 timestep after the last in the run of consecutive coin flips.</p>\n\n<p>The required pmf in time can be written as $(X^{t+1}\\\\mathbf{p})_k - (X^{t}\\\\mathbf{p})_k$. However numerically this involves taking away a very small number from a much larger number ($\\\\approx 1$) and restricts precision. Therefore in calculations it is better to set $X_{k,k}=0$ rather than 1. Then writing $X'$ for the resulting matrix $X'=X|X_{k,k}=0$, the pmf is $(X'^{t+1}\\\\mathbf{p})_k$. This is what is implemented in the simple R program below, which works for any $n\\\\ge 2$,</p>\n\n<pre class=\"lang-R prettyprint-override\"><code>n=4\nk=n+2\nX=matrix(c(rep(1,n),0,0, # first row\n           rep(c(1,rep(0,k)),n-2), # to half-way thru penultimate row\n           1,rep(0,k),1,1,rep(0,k-1),1,0), # replace 0 by 2 for cdf\n         byrow=T,nrow=k)/2\nX\n\nt=10000\npt=rep(0,t) # probability at time t\npv=c(1,rep(0,k-1)) # probability vector\nfor(i in 1:(t+1)) {\n  #pvk=pv[k]; # if calculating via cdf\n  pv = X %*% pv;\n  #pt[i-1]=pv[k]-pvk # if calculating via cdf\n  pt[i-1]=pv[k] # if calculating pmf\n}\n\nm=sum((1:t)*pt)\nv=sum((1:t)^2*pt)-m^2\nc(m, v)\n\npar(mfrow=c(3,1))\nplot(pt[1:100],type=\"l\")\nplot(pt[10:110],type=\"l\")\nplot(pt[1010:1110],type=\"l\")\n</code></pre>\n\n<p>The upper plot shows the pmf between 0 and 100. The lower two plots show the pmf between 10 and 110 and also between 1010 and 1110, illustrating the self-similarity and the fact that as @Glen_b says, the distribution looks like it can be approximated by a geometric distribution after a settling down period.</p>\n\n<p><img src=\"http://i.stack.imgur.com/PDGte.jpg\" alt=\"enter image description here\"></p>\n\n<p>It's possible to investigate this behaviour further using an eigenvector decomposition of $X$. Doing so shows that the for sufficiently large $t$, $p_{t+1}\\\\approx c(n)p_t$, where $c(n)$ is the solution of the equation $2^{n+1}c^n(c-1)+1=0$. This approximation gets better with increasing $n$ and is excellent for $t$ in the range from about 30 to 50, depending on the value of $n$, as shown in the plot of log error below for computing $p_{100}$ (rainbow colours, red on the left for $n=2$). (In fact for numerical reasons, it would actually be better to use the geometric approximation for probabilities when $t$ is larger.)</p>\n\n<p><img src=\"http://i.stack.imgur.com/BXsuQ.jpg\" alt=\"enter image description here\"></p>\n\n<p>I suspect(ed) there might be a closed form available for the distribution because the means and variances as I have calculated them as follows</p>\n\n<p>$$\n\\\\begin{array}{r|rr}\nn &amp; \\\\text{Mean} &amp; \\\\text{Variance} \\\\\\\\\n\\\\hline\n2 &amp;7&amp;  24&amp; \\\\\\\\\n3 &amp;15&amp;  144&amp; \\\\\\\\\n4 &amp;31&amp;  736&amp; \\\\\\\\\n5 &amp;63&amp;  3392&amp; \\\\\\\\\n6 &amp;127&amp;  14720&amp; \\\\\\\\\n7 &amp;255&amp;  61696&amp; \\\\\\\\\n8 &amp;511&amp;  253440&amp; \\\\\\\\\n9 &amp;1023&amp;  1029120&amp; \\\\\\\\\n10&amp;2047&amp;  4151296&amp; \\\\\\\\\n\\\\end{array}\n$$</p>\n\n<p>(I had to bump up the number up the time horizon to <code>t=100000</code> to get this but the program still ran for all $n=2,\\\\ldots,10$ in less than about 10 seconds.) The means in particular follow a very obvious pattern; the variances less so. I have solved a simpler, 3-state transition system in the past, but so far I'm having no luck with a simple analytic solution to this one. Perhaps there's some useful theory that I'm not aware of, e.g. relating to transition matrices.</p>\n\n<p><em>Edit</em>: after a lot of false starts I came up with a recurrence formula. Let $p_{i,t}$ be the probability of being in state $H_i$ at time $t$. Let $q_{*,t}$ be the cumulative probability of being in state $H_*$, i.e. the final state, at time $t$. NB</p>\n\n<ul>\n<li>For any given $t$, $p_{i,t}, 0\\\\le i\\\\le n$ and $q_{*,t}$ are a probability distribution over space $i$ , and immediately below I use the fact that their probabilities add to 1.</li>\n<li>$p_{*,t}$ form a probability distribution over time $t$. Later, I use this fact in deriving the means and variances.</li>\n</ul>\n\n<p>The probability of being at the first state at time $t+1$, i.e. no heads, is given by the transition probabilities from states that can return to it from time $t$ (using the theorem of total probability).\n\\\\begin{align}\np_{0,t+1}\n&amp;= \\\\frac12p_{0,t} + \\\\frac12p_{1,t} + \\\\ldots \\\\frac12p_{n-1,t}\\\\\\\\\n&amp;= \\\\frac12\\\\sum_{i=0}^{n-1}p_{i,t}\\\\\\\\\n&amp;= \\\\frac12\\\\left( 1-p_{n,t}-q_{*,t} \\\\right)\n\\\\end{align}\nBut to get from state $H_0$ to $H_{n-1}$ takes $n-1$ steps, hence $p_{n-1,t+n-1} = \\\\frac1{2^{n-1}}p_{0,t}$ and\n$$ p_{n-1,t+n} = \\\\frac1{2^n}\\\\left( 1-p_{n,t}-q_{*,t} \\\\right)$$\nOnce again by the theorem of total probability the probability of being at state $H_n$ at time $t+1$ is\n\\\\begin{align}\np_{n,t+1}\n&amp;= \\\\frac12p_{n,t} + \\\\frac12p_{n-1,t}\\\\\\\\\n&amp;= \\\\frac12p_{n,t} +  \\\\frac1{2^{n+1}}\\\\left( 1-p_{n,t-n}-q_{*,t-n} \\\\right)\\\\;\\\\;\\\\;(\\\\dagger)\\\\\\\\\n\\\\end{align}\nand using the fact that $q_{*,t+1}-q_{*,t}=\\\\frac12p_{n,t} \\\\implies p_{n,t} = 2q_{*,t+1}-2q_{*,t}$,\n\\\\begin{align}\n2q_{*,t+2} - 2q_{*,t+1} &amp;= q_{*,t+1}-q_{*,t}+\\\\frac1{2^{n+1}}\\\\left( 1-2q_{*,t-n+1}+q_{*,t-n} \\\\right)\n\\\\end{align}\nHence, changing $t\\\\to t+n$,\n$$2q_{*,t+n+2} - 3q_{*,t+n+1} +q_{*,t+n} + \\\\frac1{2^n}q_{*,t+1} - \\\\frac1{2^{n+1}}q_{*,t} - \\\\frac1{2^{n+1}} = 0$$</p>\n\n<p>This recurrence formula checks out for the cases $n=4$ and $n=6$. E.g. for $n=6$ a plot of this formula using <code>t=1:994;v=2*q[t+8]-3*q[t+7]+q[t+6]+q[t+1]/2**6-q[t]/2**7-1/2**7</code> gives machine order accuracy.</p>\n\n<p><img src=\"http://i.stack.imgur.com/5Ijxm.jpg\" alt=\"enter image description here\"></p>\n\n<p><em>Edit</em> I can't see where to go to find a closed form from this recurrence relation. However, it <em>is</em> possible to get a closed form for the mean.</p>\n\n<p>Starting from $(\\\\dagger)$, and noting that $p_{*,t+1}=\\\\frac12p_{n,t}$,\n\\\\begin{align}\np_{n,t+1}\n&amp;= \\\\frac12p_{n,t} +  \\\\frac1{2^{n+1}}\\\\left( 1-p_{n,t-n}-q_{*,t-n} \\\\right)\\\\;\\\\;\\\\;(\\\\dagger)\\\\\\\\\n2^{n+1}\\\\left(2p_{*,t+n+2}-p_{*,t+n+1}\\\\right)+2p_{*,t+1}\n&amp;= 1-q_{*,t}\n\\\\end{align}\nTaking sums from $t=0$ to $\\\\infty$ and applying the formula for the mean $E[X] = \\\\sum_{x=0}^\\\\infty (1-F(x))$ and noting that $p_{*,t}$ is a probability distribution gives\n\\\\begin{align}\n2^{n+1}\\\\sum_{t=0}^\\\\infty \\\\left(2p_{*,t+n+2}-p_{*,t+n+1}\\\\right) + 2\\\\sum_{t=0}^\\\\infty p_{*,t+1} &amp;= \\\\sum_{t=0}^\\\\infty(1-q_{*,t}) \\\\\\\\\n2^{n+1} \\\\left(2\\\\left(1-\\\\frac1{2^{n+1}}\\\\right)-\\\\;1\\\\;\\\\right) + 2 &amp;= \\\\mu \\\\\\\\\n2^{n+1} &amp;= \\\\mu\n\\\\end{align}\nThis is the mean for reaching state $H_*$; the mean for the end of the run of heads is one less than this.</p>\n\n<p><em>Edit</em> A similar approach using the formula $E[X^2] = \\\\sum_{x=0}^\\\\infty (2x+1)(1-F(x))\\\\;$ <a href=\"http://math.stackexchange.com/questions/684279/is-there-a-convenient-formula-for-variance-of-discrete-random-variable-in-terms\">from this question</a> yields the variance.\n\\\\begin{align}\n\\\\sum_{t=0}^\\\\infty(2t+1)\\\\left (2^{n+1}\\\\left(2p_{*,t+n+2}-p_{*,t+n+1}\\\\right) + 2 p_{*,t+1}\\\\right) &amp;= \\\\sum_{t=0}^\\\\infty(2t+1)(1-q_{*,t}) \\\\\\\\\n2\\\\sum_{t=0}^\\\\infty t\\\\left (2^{n+1}\\\\left(2p_{*,t+n+2}-p_{*,t+n+1}\\\\right) + 2 p_{*,t+1}\\\\right) + \\\\mu &amp;= \\\\sigma^2 + \\\\mu^2 \\\\\\\\\n2^{n+2}\\\\left(2\\\\left(\\\\mu-(n+2)+\\\\frac1{2^{n+1}}\\\\right)-(\\\\mu-(n+1))\\\\right) + 4(\\\\mu-1) &amp;\\\\\\\\+ \\\\mu &amp;= \\\\sigma^2 + \\\\mu^2 \\\\\\\\\n2^{n+2}\\\\left(2(\\\\mu-(n+2))-(\\\\mu-(n+1))\\\\right) + 5\\\\mu &amp;= \\\\sigma^2 + \\\\mu^2 \\\\\\\\\n2^{n+2}\\\\left(\\\\mu-n-3\\\\right) + 5\\\\mu &amp;= \\\\sigma^2 + \\\\mu^2 \\\\\\\\\n2^{n+2}\\\\left(\\\\mu-n-3\\\\right) -\\\\mu^2 + 5\\\\mu &amp;= \\\\sigma^2\n\\\\end{align}</p>\n\n<p>The means and variances can easily be generated programmatically. E.g. to check the means and variances from the table above use</p>\n\n<pre class=\"lang-R prettyprint-override\"><code>n=2:10\nm=c(0,2**(n+1))\nv=2**(n+2)*(m[n]-n-3) + 5*m[n] - m[n]^2\n</code></pre>\n\n<p>Finally, I'm not sure what you wanted when you wrote</p>\n\n<blockquote>\n  <p>when a tails hits and breaks the streak of heads the count would start again from the next flip.</p>\n</blockquote>\n\n<p>If you meant what is the probability distribution for the <em>next</em> time at which the first run of $n$ or more heads ends, then the crucial point is contained in this <a href=\"http://stats.stackexchange.com/questions/56134/a-serious-in-depth-problem-of-probabilities-for-flipping-coins#comment109615_56200\">comment by @Glen_b</a>, which is that the process begins again <em>after one tail</em> (c.f. the initial problem where you could get a run of $n$ or more heads immediately).</p>\n\n<p>This means that, for example, the mean time to the first event is $\\\\mu-1$, but the mean time between events is always $\\\\mu+1$ (the variance is the same). It's also possible to use a transition matrix to investigate the long-term probabilities of being in a state after the system has \"settled down\". To get the appropriate transition matrix, set $X_{k,k,}=0$ and $X_{1,k}=1$ so that the system return immediately to state $H_0$ from state $H_*$. Then the <a href=\"http://en.wikipedia.org/wiki/Markov_chain#Stationary_distribution_relation_to_eigenvectors_and_simplexes\" rel=\"nofollow\">scaled first eigenvector of this new matrix gives the stationary probabilities</a>. With $n=4$ these stationary probabilities are</p>\n\n<p>$$\n\\\\begin{array}{c|cccccc}\n&amp; \\\\text{probability}  \\\\\\\\\n\\\\hline\nH_0 &amp; 0.48484848 \\\\\\\\ \nH_1 &amp; 0.24242424 \\\\\\\\\nH_2 &amp; 0.12121212 \\\\\\\\\nH_3 &amp; 0.06060606 \\\\\\\\\nH_4 &amp; 0.06060606 \\\\\\\\\nH_* &amp; 0.03030303\n\\\\end{array}\n$$\nThe expected time between states is given by the reciprocal of the probability. So the expected time between visits to $H_* = 1/0.03030303 = 33 = \\\\mu + 1$.</p>\n\n<p><em>Appendix</em>: Python program used to generate exact probabilities for <code>n</code> = number of consecutive heads over <code>N</code> tosses.</p>\n\n<pre class=\"lang-R prettyprint-override\"><code>import itertools, pylab\n\ndef countinlist(n, N):\n    count = [0] * N\n    sub = 'h'*n+'t'\n    for string in itertools.imap(''.join, itertools.product('ht', repeat=N+1)):\n        f = string.find(sub)\n        if (f&gt;=0):\n            f = f + n -1 # don't count t, and index in count from zero \n            count[f] = count[f] +1\n            # uncomment the following line to print all matches\n            # print \"found at\", f+1, \"in\", string\n    return count, 1/float((2**(N+1)))\n\nn = 4\nN = 24\ncounts, probperevent = countinlist(n,N)\nprobs = [count*probperevent for count in counts]\n\nfor i in range(N):\n    print '{0:2d} {1:.10f}'.format(i+1,probs[i]) \npylab.title('Probabilities of getting {0} consecutive heads in {1} tosses'.format(n, N))\npylab.xlabel('toss')\npylab.ylabel('probability')\npylab.plot(range(1,(N+1)), probs, 'o')\npylab.show()\n</code></pre>\n"
      maxValue: uses mathematical and statistical methods to improve efficiency
    claim:
    - '@id': tables/posts#col-body-description
      '@type': Claim
      statement: the body of the post
      about: tables/posts#col-body
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-body]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-owneruserid
    '@type': Column
    name: OwnerUserId
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 8
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.OwnerUserId
    evidence: [references/database-schema#posts]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 1392
      distinctCount: 21979
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: -1
      maxValue: 55746
    claim:
    - '@id': tables/posts#col-owneruserid-description
      '@type': Claim
      statement: the id of the owner user
      about: tables/posts#col-owneruserid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-owneruserid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-lasactivitydate
    '@type': Column
    name: LasActivityDate
    belongsToTable: tables/posts
    sqlType: DATETIME
    position: 9
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.LasActivityDate
    evidence: [references/database-schema#posts]
    semanticRole: time
    altLabel: Last Activity Date
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 72647
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2009-02-02 14:24:31.0'
      maxValue: '2014-09-14 02:54:13.0'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/posts#col-lasactivitydate-description
      '@type': Claim
      statement: the last activity date
      about: tables/posts#col-lasactivitydate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-lasactivitydate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-title
    '@type': Column
    name: Title
    belongsToTable: tables/posts
    sqlType: TEXT
    position: 10
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.Title
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 49054
      distinctCount: 42877
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '  How to perform pooled cross-sectional time series analysis?'
      maxValue: “The statistician should set the probability of Type I error as low as possible”
      foldedDistinctCount: 42869
    claim:
    - '@id': tables/posts#col-title-description
      '@type': Claim
      statement: the title of the post
      about: tables/posts#col-title
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-title]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-tags
    '@type': Column
    name: Tags
    belongsToTable: tables/posts
    sqlType: TEXT
    position: 11
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.Tags
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 49054
      distinctCount: 28528
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: <ab-test>
      maxValue: <zipf>
      frequentValue:
      - {'@type': ValueCount, storedValue: <regression>, valueRowCount: 422}
      - {'@type': ValueCount, storedValue: <r>, valueRowCount: 301}
      - {'@type': ValueCount, storedValue: <probability>, valueRowCount: 251}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-tags-description
      '@type': Claim
      statement: the tag of the post
      about: tables/posts#col-tags
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-tags]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-answercount
    '@type': Column
    name: AnswerCount
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 12
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.AnswerCount
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 49054
      distinctCount: 31
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 136
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 17869}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 13911}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 7280}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 2351}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 818}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 295}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 148}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 76}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 63}
      - {'@type': ValueCount, storedValue: 10, valueRowCount: 18}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-answercount-description
      '@type': Claim
      statement: the total number of answers of the post
      about: tables/posts#col-answercount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-answercount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-answercount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. AnswerCount is a count of answers per post, so summing over posts gives the total number of answers.'
      about: tables/posts#col-answercount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-commentcount
    '@type': Column
    name: CommentCount
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 13
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.CommentCount
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 0
      distinctCount: 39
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 45
      frequentValue:
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 38553}
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 15091}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 12741}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 7965}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 5645}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 3699}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 2636}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 1723}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 1210}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 844}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-commentcount-description
      '@type': Claim
      statement: the total number of comments of the post
      about: tables/posts#col-commentcount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-commentcount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-commentcount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. CommentCount is a count of comments per post, so summing over posts gives the total number of comments.'
      about: tables/posts#col-commentcount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-favoritecount
    '@type': Column
    name: FavoriteCount
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 14
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.FavoriteCount
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 78723
      distinctCount: 77
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 0
      maxValue: 233
      frequentValue:
      - {'@type': ValueCount, storedValue: 1, valueRowCount: 6909}
      - {'@type': ValueCount, storedValue: 2, valueRowCount: 2489}
      - {'@type': ValueCount, storedValue: 3, valueRowCount: 995}
      - {'@type': ValueCount, storedValue: 0, valueRowCount: 885}
      - {'@type': ValueCount, storedValue: 4, valueRowCount: 571}
      - {'@type': ValueCount, storedValue: 5, valueRowCount: 338}
      - {'@type': ValueCount, storedValue: 6, valueRowCount: 215}
      - {'@type': ValueCount, storedValue: 7, valueRowCount: 169}
      - {'@type': ValueCount, storedValue: 8, valueRowCount: 108}
      - {'@type': ValueCount, storedValue: 9, valueRowCount: 84}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-favoritecount-description
      '@type': Claim
      statement: the total number of favorites of the post
      about: tables/posts#col-favoritecount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-favoritecount]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-favoritecount-scale
      '@type': Claim
      statement: 'Scale: more favorite count refers to more valuable posts.'
      about: tables/posts#col-favoritecount
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-favoritecount]
      lifecycle: candidate
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: not-possible
      quote: more favorite count refers to more valuable posts.
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-favoritecount-aggregation
      '@type': Claim
      statement: 'Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. FavoriteCount is a count of favorites per post, so summing over posts gives the total number of favorites.'
      about: tables/posts#col-favoritecount
      scope: scopes/snapshot-v1
      evidenceBasis: hypothesized
      evidence: [references/database-schema#posts, references/database-snapshot]
      lifecycle: candidate
      extractionMethod: model-proposal
      quoteIntegrity: not-applicable
      dataCrossCheck: not-possible
      aggregation: additive
      assessment: {'@type': Assessment, supportState: unknown}
  - '@id': tables/posts#col-lasteditoruserid
    '@type': Column
    name: LastEditorUserId
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 15
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.LastEditorUserId
    evidence: [references/database-schema#posts]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 47361
      distinctCount: 6578
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: -1
      maxValue: 55733
    claim:
    - '@id': tables/posts#col-lasteditoruserid-description
      '@type': Claim
      statement: the id of the last editor
      about: tables/posts#col-lasteditoruserid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-lasteditoruserid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-lasteditdate
    '@type': Column
    name: LastEditDate
    belongsToTable: tables/posts
    sqlType: DATETIME
    position: 16
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.LastEditDate
    evidence: [references/database-schema#posts]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 46934
      distinctCount: 44925
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2010-07-19 19:21:15.0'
      maxValue: '2014-09-14 02:54:13.0'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/posts#col-lasteditdate-description
      '@type': Claim
      statement: the last edit date
      about: tables/posts#col-lasteditdate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-lasteditdate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-communityowneddate
    '@type': Column
    name: CommunityOwnedDate
    belongsToTable: tables/posts
    sqlType: DATETIME
    position: 17
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.CommunityOwnedDate
    evidence: [references/database-schema#posts]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 89499
      distinctCount: 1938
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2010-07-19 19:13:28.0'
      maxValue: '2014-09-11 14:06:19.0'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/posts#col-communityowneddate-description
      '@type': Claim
      statement: the community owned date
      about: tables/posts#col-communityowneddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-communityowneddate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-parentid
    '@type': Column
    name: ParentId
    belongsToTable: tables/posts
    sqlType: INTEGER
    position: 18
    required: false
    declaredNotNull: false
    datatype: xsd:integer
    label: posts.ParentId
    evidence: [references/database-schema#posts]
    semanticRole: reference
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 44211
      distinctCount: 29006
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1
      maxValue: 115375
    claim:
    - '@id': tables/posts#col-parentid-description
      '@type': Claim
      statement: the id of the parent post
      about: tables/posts#col-parentid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-parentid]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
    - '@id': tables/posts#col-parentid-missing-values
      '@type': Claim
      statement: 'Missing values (null): the post is the root post. Stored: 44211 SQL NULL, 0 empty strings.'
      about: tables/posts#col-parentid
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-parentid]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: If the parent id is null, the post is the root post.
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-closeddate
    '@type': Column
    name: ClosedDate
    belongsToTable: tables/posts
    sqlType: DATETIME
    position: 19
    required: false
    declaredNotNull: false
    datatype: xsd:dateTime
    label: posts.ClosedDate
    evidence: [references/database-schema#posts]
    semanticRole: time
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 90356
      distinctCount: 1610
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: '2010-07-19 20:19:46.0'
      maxValue: '2014-09-13 19:29:33.0'
      description: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.
    claim:
    - '@id': tables/posts#col-closeddate-description
      '@type': Claim
      statement: the closed date of the post
      about: tables/posts#col-closeddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-closeddate]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported, rationale: 'Critic: The passage''s value description says ''if ClosedDate is null or empty, it means this post is not well-finished; if CloseDate is not null or empty, it means this post has well-finished'', but the record''s text only states ''the closed date of the post'' and omits the documented interpretation. The record does not faithfully reproduce the passage''s value description.'}
    - '@id': tables/posts#col-closeddate-missing-values
      '@type': Claim
      statement: 'Missing values (null or empty string): this post is not well-finished. Stored: 90356 SQL NULL, 0 empty strings.'
      about: tables/posts#col-closeddate
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-closeddate]
      lifecycle: accepted
      extractionMethod: model-extraction
      quoteIntegrity: passed
      dataCrossCheck: passed
      quote: if ClosedDate is null or empty, it means this post is not well-finished
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-ownerdisplayname
    '@type': Column
    name: OwnerDisplayName
    belongsToTable: tables/posts
    sqlType: TEXT
    position: 20
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.OwnerDisplayName
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 89457
      distinctCount: 1613
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: 1800 INFORMATION
      maxValue: ʞɔıu
      frequentValue:
      - {'@type': ValueCount, storedValue: user28, valueRowCount: 178}
      - {'@type': ValueCount, storedValue: user25658, valueRowCount: 82}
      - {'@type': ValueCount, storedValue: user5644, valueRowCount: 52}
      frequentValuesComplete: false
      foldedDistinctCount: 1603
    claim:
    - '@id': tables/posts#col-ownerdisplayname-description
      '@type': Claim
      statement: the display name of the post owner
      about: tables/posts#col-ownerdisplayname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-ownerdisplayname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  - '@id': tables/posts#col-lasteditordisplayname
    '@type': Column
    name: LastEditorDisplayName
    belongsToTable: tables/posts
    sqlType: TEXT
    position: 21
    required: false
    declaredNotNull: false
    datatype: xsd:string
    label: posts.LastEditorDisplayName
    evidence: [references/database-schema#posts]
    profile:
      '@type': Profile
      snapshot: references/database-snapshot
      populationSize: 91966
      nullCount: 91501
      distinctCount: 59
      sampled: false
      profileTemplate: kordp:column-profile-sqlite
      minValue: Bluey The Dog
      maxValue: user9410
      frequentValue:
      - {'@type': ValueCount, storedValue: user10525, valueRowCount: 166}
      - {'@type': ValueCount, storedValue: user28, valueRowCount: 70}
      - {'@type': ValueCount, storedValue: user5644, valueRowCount: 63}
      - {'@type': ValueCount, storedValue: user25658, valueRowCount: 54}
      - {'@type': ValueCount, storedValue: user7997, valueRowCount: 13}
      - {'@type': ValueCount, storedValue: user13253, valueRowCount: 12}
      - {'@type': ValueCount, storedValue: user35349, valueRowCount: 11}
      - {'@type': ValueCount, storedValue: user9410, valueRowCount: 9}
      - {'@type': ValueCount, storedValue: user14281, valueRowCount: 6}
      - {'@type': ValueCount, storedValue: user14071, valueRowCount: 4}
      frequentValuesComplete: false
    claim:
    - '@id': tables/posts#col-lasteditordisplayname-description
      '@type': Claim
      statement: the display name of the last editor
      about: tables/posts#col-lasteditordisplayname
      scope: scopes/snapshot-v1
      evidenceBasis: documented
      evidence: [references/database-description#posts-lasteditordisplayname]
      lifecycle: accepted
      extractionMethod: verbatim
      quoteIntegrity: not-applicable
      assessment: {'@type': Assessment, supportState: supported}
  primaryKey: [Id]
foreignKey: [mappings/posts-lasteditoruserid-to-users, mappings/posts-owneruserid-to-users, mappings/posts-parentid-to-posts]
snapshot: references/database-snapshot
lifecycle: accepted
rowCount: 91966
claim:
- '@id': tables/posts#row-meaning
  '@type': Claim
  statement: Each row represents a single post in the codebase community, which can be a question, an answer, or another post type.
  about: tables/posts
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#posts, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
- '@id': tables/posts#table-description
  '@type': Claim
  statement: The posts table stores all posts made in the community, including questions and answers. Each post has an identifier, a type, content, authorship, timestamps, and various counts such as score, views, answers, comments, and favorites. Posts can be linked to parent posts (for answers) and to users as owners or editors.
  about: tables/posts
  scope: scopes/snapshot-v1
  evidenceBasis: hypothesized
  evidence: [references/database-schema#posts, references/database-snapshot]
  lifecycle: candidate
  extractionMethod: model-proposal
  quoteIntegrity: not-applicable
  assessment: {'@type': Assessment, supportState: unknown}
knowledgeGap:
- '@id': tables/posts#gap-2
  '@type': KnowledgeGap
  label: Meaning of PostTypeId codes
  description: What does each integer value of `posts.PostTypeId` mean?
  scope: scopes/snapshot-v1
  about: [tables/posts#col-posttypeid]
- '@id': tables/posts#gap-5
  '@type': KnowledgeGap
  label: Which date is the business date in posts
  description: Which of `posts.CreaionDate`, `posts.LasActivityDate`, `posts.LastEditDate`, `posts.CommunityOwnedDate`, and `posts.ClosedDate` is the relevant date for a typical query about a post's lifecycle?
  scope: scopes/snapshot-v1
  about: [tables/posts#col-creaiondate, tables/posts#col-lasactivitydate, tables/posts#col-lasteditdate, tables/posts#col-communityowneddate, tables/posts#col-closeddate]
---

# Table `posts`

- **row meaning** (candidate, hypothesized, model-proposal): Each row represents a single post in the codebase community, which can be a question, an answer, or another post type.
- **table description** (candidate, hypothesized, model-proposal): The posts table stores all posts made in the community, including questions and answers. Each post has an identifier, a type, content, authorship, timestamps, and various counts such as score, views, answers, comments, and favorites. Posts can be linked to parent posts (for answers) and to users as owners or editors.

Each row is one [post](../concepts/post.md) (candidate): A post in the codebase community, identified by posts.Id, referenced by comments, postHistory, postLinks, tags, and votes. Named by `Title`.

Rows: 91966.

## Columns

| Column | SQL type | Key | NULLs | Distinct | Min | Max | Frequent values | Description |
|---|---|---|---|---|---|---|---|---|
| `Id` | INTEGER | PK | 0 | 91966 | 1 | 115378 |  | the post id (accepted, documented, verbatim) |
| `PostTypeId` | INTEGER |  | 0 | 7 | 1 | 7 | all 7 values: `2` (47755), `1` (42912), `5` (640), `4` (639), `6` (9), `3` (6), `7` (5) | the id of the post type (accepted, documented, verbatim) |
| `AcceptedAnswerId` | INTEGER |  | 77269 | 14697 | 5 | 115345 |  | the accepted answer id of the post (accepted, documented, verbatim) |
| `CreaionDate` | DATETIME |  | 0 | 91255 | 2009-02-02 14:21:12.0 | 2014-09-14 02:09:23.0 |  | the creation date of the post (accepted, documented, verbatim) |
| `Score` | INTEGER |  | 0 | 130 | -19 | 192 | 10 most frequent of 130 values, 94% of the non-NULL rows: `1` (23215), `0` (20194), `2` (15477), `3` (10067), `4` (6320), `5` (4208), `6` (2893), `7` (1975), `8` (1331), `9` (973) | the score of the post (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. Score is a per-post numeric score that can be summed across posts to get a total score. (candidate, hypothesized, model-proposal, data check not-possible) <br> measurement of concept [score](../concepts/score.md): score of the post (candidate) |
| `ViewCount` | INTEGER |  | 49054 | 3714 | 1 | 175495 |  | the view count of the post (accepted, documented, verbatim) <br> Scale: Higher view count means the post has higher popularity (candidate, documented, model-extraction, data check not-possible) Quote: “Higher view count means the post has higher popularity” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. ViewCount is a count of views per post, so summing over posts gives the total number of views. (candidate, hypothesized, model-proposal, data check not-possible) |
| `Body` | TEXT |  | 220 | 91732 | <p>If I have understood correctly, then… | uses mathematical and statistical method… |  | the body of the post (accepted, documented, verbatim) |
| `OwnerUserId` | INTEGER | FK | 1392 | 21979 | -1 | 55746 |  | the id of the owner user (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who owns the post (candidate); a user is named by `users.DisplayName` |
| `LasActivityDate` | DATETIME |  | 0 | 72647 | 2009-02-02 14:24:31.0 | 2014-09-14 02:54:13.0 |  | the last activity date (accepted, documented, verbatim) |
| `Title` | TEXT |  | 49054 | 42877 |   How to perform pooled cross-sectional… | “The statistician should set the probabi… |  | the title of the post (accepted, documented, verbatim) <br> names concept [post](../concepts/post.md): title of the post (candidate) |
| `Tags` | TEXT |  | 49054 | 28528 | <ab-test> | <zipf> | 3 most frequent of 28528 values, 2% of the non-NULL rows: `<regression>` (422), `<r>` (301), `<probability>` (251) | the tag of the post (accepted, documented, verbatim) |
| `AnswerCount` | INTEGER |  | 49054 | 31 | 0 | 136 | 10 most frequent of 31 values, 99% of the non-NULL rows: `1` (17869), `0` (13911), `2` (7280), `3` (2351), `4` (818), `5` (295), `6` (148), `7` (76), `8` (63), `10` (18) | the total number of answers of the post (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. AnswerCount is a count of answers per post, so summing over posts gives the total number of answers. (candidate, hypothesized, model-proposal, data check not-possible) |
| `CommentCount` | INTEGER |  | 0 | 39 | 0 | 45 | 10 most frequent of 39 values, 97% of the non-NULL rows: `0` (38553), `1` (15091), `2` (12741), `3` (7965), `4` (5645), `5` (3699), `6` (2636), `7` (1723), `8` (1210), `9` (844) | the total number of comments of the post (accepted, documented, verbatim) <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. CommentCount is a count of comments per post, so summing over posts gives the total number of comments. (candidate, hypothesized, model-proposal, data check not-possible) |
| `FavoriteCount` | INTEGER |  | 78723 | 77 | 0 | 233 | 10 most frequent of 77 values, 96% of the non-NULL rows: `1` (6909), `2` (2489), `3` (995), `0` (885), `4` (571), `5` (338), `6` (215), `7` (169), `8` (108), `9` (84) | the total number of favorites of the post (accepted, documented, verbatim) <br> Scale: more favorite count refers to more valuable posts. (candidate, documented, model-extraction, data check not-possible) Quote: “more favorite count refers to more valuable posts.” <br> Aggregation: additive; a SUM adds up the same quantity across rows that measure the same thing in the same unit. FavoriteCount is a count of favorites per post, so summing over posts gives the total number of favorites. (candidate, hypothesized, model-proposal, data check not-possible) |
| `LastEditorUserId` | INTEGER | FK | 47361 | 6578 | -1 | 55733 |  | the id of the last editor (accepted, documented, verbatim) <br> refers to concept [user](../concepts/user.md): user who last edited the post (candidate); a user is named by `users.DisplayName` |
| `LastEditDate` | DATETIME |  | 46934 | 44925 | 2010-07-19 19:21:15.0 | 2014-09-14 02:54:13.0 |  | the last edit date (accepted, documented, verbatim) |
| `CommunityOwnedDate` | DATETIME |  | 89499 | 1938 | 2010-07-19 19:13:28.0 | 2014-09-11 14:06:19.0 |  | the community owned date (accepted, documented, verbatim) |
| `ParentId` | INTEGER | FK | 44211 | 29006 | 1 | 115375 |  | the id of the parent post (accepted, documented, verbatim) <br> missing-values: Missing values (null): the post is the root post. Stored: 44211 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “If the parent id is null, the post is the root post.” |
| `ClosedDate` | DATETIME |  | 90356 | 1610 | 2010-07-19 20:19:46.0 | 2014-09-13 19:29:33.0 |  | the closed date of the post (accepted, documented, verbatim) Note: Critic: The passage's value description says 'if ClosedDate is null or empty, it means this post is not well-finished; if CloseDate is not null or empty, it means this post has well-finished', but the record's text only states 'the closed date of the post' and omits the documented interpretation. The record does not faithfully reproduce the passage's value description. <br> missing-values: Missing values (null or empty string): this post is not well-finished. Stored: 90356 SQL NULL, 0 empty strings. (accepted, documented, model-extraction, data check passed) Quote: “if ClosedDate is null or empty, it means this post is not well-finished” |
| `OwnerDisplayName` | TEXT |  | 89457 | 1613 | 1800 INFORMATION | ʞɔıu | 3 most frequent of 1613 values, 12% of the non-NULL rows: `user28` (178), `user25658` (82), `user5644` (52) | the display name of the post owner (accepted, documented, verbatim) |
| `LastEditorDisplayName` | TEXT |  | 91501 | 59 | Bluey The Dog | user9410 | 10 most frequent of 59 values, 87% of the non-NULL rows: `user10525` (166), `user28` (70), `user5644` (63), `user25658` (54), `user7997` (13), `user13253` (12), `user35349` (11), `user9410` (9), `user14281` (6), `user14071` (4) | the display name of the last editor (accepted, documented, verbatim) |

Frequent values are given as stored, with the number of rows that hold them; NULL is not counted. Long text values are shortened (…). Key: PK primary key, FK declared foreign key, ref a relationship found in the data or the documentation (see Relationships). Each description carries its status: lifecycle, evidence basis and how it was obtained. Statements marked `model-extraction`: Model extraction with a verified quote; the interpretation was not checked independently. Statements marked `model-proposal`: Model proposal without a source passage.

Measured storage patterns: `CreaionDate`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values. `LasActivityDate`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values. `LastEditDate`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values. `CommunityOwnedDate`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values. `ClosedDate`: Stored as text in the date format YYYY-MM-DD hh:mm[:ss]; in the first 1000 non-NULL values.

Documented alternative names: `CreaionDate`: Creation Date; `LasActivityDate`: Last Activity Date

Values that differ only in case or surrounding spaces: `Title` has 42877 distinct values, 42869 when case and surrounding spaces are ignored; `OwnerDisplayName` has 1613 distinct values, 1603 when case and surrounding spaces are ignored. SQL compares the stored strings, so a filter or GROUP BY treats them as different values; that they mean the same is not documented.

## Relationships

- [comments.PostId → posts.Id](../mappings/comments-postid-to-posts.md) (accepted, declared): *commented post* (inverse *comments*), the `posts` row is the post on which the comment was made ([post](../concepts/post.md))
- [postHistory.PostId → posts.Id](../mappings/posthistory-postid-to-posts.md) (accepted, declared): *history subject* (inverse *history entries*), the `posts` row is the post whose history event is recorded ([post](../concepts/post.md))
- [postLinks.PostId → posts.Id](../mappings/postlinks-postid-to-posts.md) (accepted, declared): *source post* (inverse *outgoing links*), the `posts` row is the post from which the link originates ([post](../concepts/post.md))
- [postLinks.RelatedPostId → posts.Id](../mappings/postlinks-relatedpostid-to-posts.md) (accepted, declared): *related post* (inverse *incoming links*), the `posts` row is the post to which the link points ([post](../concepts/post.md))
- [posts.LastEditorUserId → users.Id](../mappings/posts-lasteditoruserid-to-users.md) (accepted, declared): *last editor* (inverse *last edited posts*), the `users` row is the user who last edited the post ([user](../concepts/user.md))
- [posts.OwnerUserId → users.Id](../mappings/posts-owneruserid-to-users.md) (accepted, declared): *post owner* (inverse *owned posts*), the `users` row is the user who owns the post ([user](../concepts/user.md))
- [posts.ParentId → posts.Id](../mappings/posts-parentid-to-posts.md) (accepted, declared)
- [tags.ExcerptPostId → posts.Id](../mappings/tags-excerptpostid-to-posts.md) (accepted, declared): *excerpt post* (inverse *tag excerpt for*), the `posts` row is the post that serves as the tag's excerpt ([post](../concepts/post.md))
- [tags.WikiPostId → posts.Id](../mappings/tags-wikipostid-to-posts.md) (candidate, data-proposal): *wiki post* (inverse *tag wiki for*), the `posts` row is the post that serves as the tag's wiki ([post](../concepts/post.md))
- [votes.PostId → posts.Id](../mappings/votes-postid-to-posts.md) (accepted, declared): *voted post* (inverse *votes*), the `posts` row is the post that received the vote ([post](../concepts/post.md))

## Paths through other tables

Tables reached through a table that refers to both. Each relationship of the path is on its own page; a linking table with several rows per row of this table multiplies rows in a join.

- through [`comments`](../tables/comments.md) to [`users`](../tables/users.md); `comments` rows per `posts` row that has any (`comments.PostId`: 3.3 on average).
- through [`postHistory`](../tables/posthistory.md) to [`users`](../tables/users.md); `postHistory` rows per `posts` row that has any (`postHistory.PostId`: 3.3 on average).
- through [`votes`](../tables/votes.md) to [`users`](../tables/users.md); `votes` rows per `posts` row that has any (`votes.PostId`: 4.5 on average).

## Open questions

Raised by the builder model; the documentation does not answer them.

- What does each integer value of `posts.PostTypeId` mean? Affects: posts.PostTypeId.
- Which of `posts.CreaionDate`, `posts.LasActivityDate`, `posts.LastEditDate`, `posts.CommunityOwnedDate`, and `posts.ClosedDate` is the relevant date for a typical query about a post's lifecycle? Affects: posts.CreaionDate, posts.LasActivityDate, posts.LastEditDate, posts.CommunityOwnedDate, posts.ClosedDate.
