Ancillary files for the paper

    "A linear bound for the rectangular Rota basis problem"
    by Sidhartha Mani and Pranjal Mittal (Coresource AI, Inc.)

The ancillary material includes formal proofs in Lean 4 with Mathlib and finite
checks of the compression lemma.

FILES

  README.md
      The statements proved, the layout of the development, the list of axioms used
      and the build instructions.

  RotaRectangular.lean, RotaRectangular/, lakefile.toml, lean-toolchain, lake-manifest.json
      The Lean development.

      RotaRectangular/Allocation.lean
          Occurrence ranks and the selection argument of Lemma 2.1.
      RotaRectangular/Subdivision.lean, Simplex.lean
          Sperner's lemma and the open-cover statement of Lemma 3.1.
      RotaRectangular/Profiles.lean, Greedy.lean, Steps.lean, Lovasz.lean, Averages.lean,
      Rows.lean, Estimates.lean, Peak.lean
          Flat profiles, integrated ranks and the estimates of Section 4.
      RotaRectangular/Compression.lean
          The compression lemma, Lemma 5.1.
      RotaRectangular/Scales.lean, Budget.lean, Parameters.lean, Main.lean, Scores.lean
          Cell scales, independent parameters and strict winners in Section 6.
      RotaRectangular/Partition.lean, Core.lean, Theorem.lean
          The assembly in Section 7, Theorem 1.1 and Corollary 1.2.

  Audit.lean
      Both final statements in Mathlib terms, and the axioms used by each
      listed declaration.

  scripts/verify.py, scripts/Replay.lean
      Build, axiom check and kernel replay of every project module.

  scripts/check_compression.py
      Integer checks of Lemma 5.1 on small matroids.

HOW TO REPRODUCE

  Install elan (the Lean toolchain manager), Git and Python 3.10 or later. In the
  directory containing lakefile.toml run

  lake exe cache get && python3 scripts/verify.py

  The script builds the project and runs "lake env lean Audit.lean". Each axiom
  report must list only propext, Classical.choice and Quot.sound. The final
  statements are

      RotaRectangular.rectangularBases
      RotaRectangular.commonCore

  To run the finite checks, use

  python3 scripts/check_compression.py

  To typeset the paper, run pdflatex rota_rectangular.tex in paper/ three times.

LICENSE

  The paper (rota_rectangular.tex and rota_rectangular.pdf) is licensed under the
  Creative Commons Attribution 4.0 International License. See paper/LICENSE.
  The Lean development and the Python scripts are licensed under the Apache
  License 2.0. See LICENSE in the top directory.
