#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;
 
if($ARGV[0] eq ''){
  error("leagueID not specified");
}
$leagueid = $ARGV[0];
openleague($leagueid);

my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];


print "Set-cookie: login=; path=/; domain=.$domain","\n";
print "Set-cookie: pass=; path=/; domain=.$domain","\n";

error("You've been logged out.<br><a href=$script_path/login.cgi?$leagueid>Login Here</a>");
