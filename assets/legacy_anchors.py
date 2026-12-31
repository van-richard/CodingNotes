"""Keep links to headings from the published notes working after reorganization."""

from docutils import nodes
from sphinx.util import logging

logger = logging.getLogger(__name__)

# Current section ID, dropdown title or "More notes" links -> old fragments.
# These IDs are local to an HTML page. Several old pages used the same labels.
ALIASES = {
    '00-quickstart/01terminal': {
        'navigating': ['where-are-we', 'what-files-folders-are-here', 'enter-exit-folders'],
        'file-management': [
            'how-to-make-a-new-folder-directory', 'copy-using-cp',
            'moving-renaming-with-mv', 'deleting-files-and-or-folders-with-rm',
        ],
    },
    '00-quickstart/03Supercomputer': {
        'what-is-ssh': [
            'accessing-the-hpc', 'remote-login', 'what-is-the-hostname',
            'task-accessing-the-hpc',
        ],
        'wait-am-i-still-on-my-laptop': ['pre-installed-softwares'],
        'what-is-slurm': ['hpc-job-managmer', 'slurm-language', 'directives-sbatch'],
        'What were those commands that all start with an s again?': ['hpc-resources'],
        'More notes': ['slurm-scripts'],
    },
    '00-quickstart/06PDBFiles': {
        'Why is there so much stuff before the coordinates?': ['summary-records-in-pdb-files'],
        'what-are-atom-lines-in-pdb-files': ['atom-lines-pdb-1aki'],
        'What do all the columns mean?': ['chain-identifiers-column-5-of-atom'],
        'What are occupancy and B-factor?': ['what-is-occupancy', 'what-is-b-factor'],
        'What are those TER and HETATM lines?': ['chains-are-separated-by-ter-lines'],
    },
    '00-quickstart/07XYZFiles': {
        'Open the entire ala.xyz file': ['open-the-ala-xyz-file'],
        'More notes': ['additional-resources'],
    },
    '01-commandline/bash/bash': {
        'Redirect commands to a file with EOF': ['redirect-commands-to-a-file-with-eof'],
        # Loops and functions now have their own pages linked from here.
        'More notes': [
            'automating-repetitive-tasks-with-bash-loops', 'example-for-loops',
            'example-while-loops', 'functions',
            'adding-choices-options-to-script-with-case-statements',
        ],
    },
    '01-commandline/bash/bash-functions': {
        'adding-choices-with-case': ['adding-choices-options-to-script-with-case-statements'],
    },
    '01-commandline/bash/bash-loops': {
        'example-with-a-for-loop': ['example-for-loops'],
        'example-with-a-while-loop': ['example-while-loops'],
    },
    '01-commandline/commands/awk': {
        'average-a-column': ['awk-can-do-math'],
        'change-the-field-separator': ['separator'],
    },
    '01-commandline/commands/cp': {'copy-folders': ['copy-folders-with-cp-r']},
    '01-commandline/commands/mv': {'rename-a-file': ['move-rename-files-and-folders']},
    '01-commandline/commands/rm': {
        'delete-a-file': ['deleting-multiple-files'],
        'remove-a-directory': ['deleting-folders'],
    },
    '01-commandline/git/git': {
        'git-for-version-control': ['git-version-control'],
        'setup': ['installation'],
        'More notes': ['ssh-connection-to-github'],
    },
    '01-commandline/git/git-branch': {
        'What about git checkout? And how do I rename or delete a branch?': ['checkout'],
    },
    '01-commandline/git/git-ccats': {
        'clone-the-repository': ['clone-github-repository', 'clone-in-sparse-mode'],
        'updating-the-repository': ['updating-the-reposiory'],
    },
    '01-commandline/vim/vi': {
        'vi-vim-text-editing': ['overview'],
        'which-mode-am-i-in': ['command-line-mode', 'optional-text-editing-modes'],
        'Getting around in Normal mode': ['key-bindings-commands-normal-mode'],
        'Line numbers, highlights and help': ['visual-configuration'],
    },
    '01-commandline/vim/vi-9': {
        'what-if-i-only-have-vi': ['install-vim-version-9-on-linux-ubuntu-20'],
    },
    '04-simulation/simple': {
        'prepare-topology-and-coordinate-files': ['prepare-topology-and-coordinate-files-inputs'],
        'visualize-and-measure-the-trajectory': ['visualize-trajectory'],
    },
    '04-simulation/distance': {
        'run-md-with-a-bash-script': ['run-md-with-bash-script'],
        'did-my-restraint-work': ['visualize-and-analysis'],
    },
    '04-simulation/tools/parmchk2': {'AmberAssist template · parmchk2.sh': ['parmchk2-sh']},
    '04-simulation/tools/pca': {
        'Example with CPPTRAJ': ['example-with-cpptraj'],
        'Example with PyTraj': ['example-with-pytraj'],
        'PCA with histograms': ['pca-with-histograms'],
    },
    '04-simulation/tools/pymbar': {'plot-a-pmf-from-pymbar': ['plot-pmf-with-pymbar']},
    '04-simulation/tools/rdf': {'radial-distribution-function-rdf': ['rdf']},
}


def restore_anchors(app, doctree, docname):
    """Add aliases only at HTML rendering time, preserving canonical IDs."""
    if app.builder.format != 'html':
        return
    page = docname.removeprefix('notebooks/')
    aliases = ALIASES.get(page, {})
    folder, _, name = page.rpartition('/')
    command = folder == '01-commandline/commands' and name not in ('toc', 'squeue')
    if not aliases and not command:
        return

    existing = {key for node in doctree.findall(nodes.Element) for key in node['ids']}
    sections = list(doctree.findall(nodes.section))
    if command:
        # Each old "Common <command> usage" now starts at the first example.
        example = next((s for s in sections if isinstance(s.parent, nodes.section)), None)
        fragment = f'common-{name}-usage'
        if example is not None and fragment not in existing:
            example['ids'].append(fragment)
            existing.add(fragment)

    destinations = {key: s for s in sections for key in s['ids']}
    for node in doctree.findall(nodes.inline):
        if 'sd-summary-text' in node['classes']:
            destinations[node.astext()] = node
    for node in doctree.findall(nodes.strong):
        if node.astext() == 'More notes':
            destinations['More notes'] = node

    for key, old_ids in aliases.items():
        missing = [old for old in old_ids if old not in existing]
        if not missing:
            continue
        if key not in destinations:
            logger.warning('Missing bookmark destination %r', key, location=docname)
            continue
        destinations[key]['ids'].extend(missing)
        existing.update(missing)


def setup(app):
    app.connect('doctree-resolved', restore_anchors)
    return {'parallel_read_safe': True, 'parallel_write_safe': True}
