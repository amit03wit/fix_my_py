#!/bin/zsh

# This script sets up python and pip aliases for the current user
# to avoid version-specific command issues on macOS.

SHELL_CONFIG="$HOME/.zshrc"

echo "Checking shell configuration..."

# Function to add alias if it doesn't exist
add_alias() {
    local alias_name=$1
    local alias_cmd=$2
    if ! grep -q "alias $alias_name=" "$SHELL_CONFIG"; then
        echo "Adding alias for $alias_name..."
        echo "alias $alias_name=\"$alias_cmd\"" >> "$SHELL_CONFIG"
    else
        echo "Alias for $alias_name already exists in $SHELL_CONFIG"
    fi
}

# Add aliases for python and pip
add_alias "python" "python3"
add_alias "pip" "pip3"

echo "\nConfiguration updated in $SHELL_CONFIG"
echo "To apply changes immediately, run:"
echo "source $SHELL_CONFIG"
echo "\nChecking current versions..."
python3 --version
pip3 --version

#Run 34 and 25
#./fix_python_path.sh
#source ~/.zshrc
