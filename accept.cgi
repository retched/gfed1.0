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

$login = $cgi->param('login');
$pass = $cgi->param('pass');

if($login eq ''){
  error("No User was specified");
  exit;
}

if(exists($roster{$login}) == 0){
  error("<b>$login</b> is not a valid login");
  exit;
}

if($roster{$login}[$c_pass] eq encrypt($pass)){
  $opplogin = $cgi->param('opplogin');
  if(exists($roster{$opplogin}) == 0){
    error("$opplogin no longer exists in this league");
    exit;
  }
  if($roster{$opplogin}[$c_hasopp] == 1){
    printpage($login,"$roster{$opplogin}[$c_name] has an opponent");
    exit;
  }
  @challenges = split(/\|/,$roster{$login}[$c_challenges]);
  foreach $chall (@challenges){
    ($tlogin,$tgimmick,$ttitle) = split(/\+/,$chall);
    if($tlogin eq $opplogin){
      $roster{$login}[$c_hasopp] = 1;
      $roster{$login}[$c_challenges] = $chall;
      $roster{$opplogin}[$c_hasopp] = 1;
      $roster{$opplogin}[$c_challenges] = "$login+$tgimmick+$ttitle";
      saveleague($leagueid);
      printpage($login,"Your Match is signed");
      exit;
    }
  }
}else{
  error("Invalid Login or password");
}
